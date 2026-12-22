#!/usr/bin/env python3
"""
Enhanced documentation generator with:
- Better type detection (bool, etc.)
- German descriptions + English poll_list names
- Smart name translation (BedienPartybetriebM2 -> c2_party_active)
- Pre-validation via telnet testing
- Better multi-value address handling
"""

import csv
import json
import re
from collections import defaultdict

# German to English translation mapping (comprehensive)
TRANSLATIONS = {
    # Operation modes
    'bedien': 'user',
    'betrieb': 'operation',
    'betriebsart': 'mode',
    'ba': 'mode',  # BA = Betriebsart
    'party': 'party',
    'partybetrieb': 'party',
    'sparbetrieb': 'economy',
    'spar': 'economy',
    'sommer': 'summer',
    'winter': 'winter',
    'absenkung': 'reduction',
    'anhebung': 'increase',
    
    # Temperatures
    'temperatur': 'temp',
    'temp': 'temp',
    'vorlauf': 'flow',
    'vorlauftemperatur': 'flow_temp',
    'ruecklauf': 'return',
    'ruecklauftemperatur': 'return_temp',
    'aussentemperatur': 'outside_temp',
    'aussen': 'outside',
    'raum': 'room',
    'raumtemperatur': 'room_temp',
    'kessel': 'boiler',
    'kesseltemperatur': 'boiler_temp',
    
    # Setpoints
    'solltemperatur': 'setpoint',
    'sollwert': 'setpoint',
    'soll': 'setpoint',
    'ist': 'actual',
    'istwert': 'actual',
    'aktuell': 'actual',
    
    # Components
    'brenner': 'burner',
    'pumpe': 'pump',
    'solar': 'solar',
    'speicher': 'storage',
    'warmwasser': 'hotwater',
    'heizkreis': 'circuit',
    'mischer': 'mixer',
    'relais': 'relay',
    'ventil': 'valve',
    'umschalt': 'switching',
    'umschaltventil': 'switching_valve',
    'kollektor': 'collector',
    
    # Settings/Config
    'konfi': 'config',
    'konfig': 'config',
    'schwelle': 'threshold',
    'schaltschwelle': 'threshold',
    'grenze': 'limit',
    'niveau': 'level',
    'neigung': 'slope',
    'gradient': 'gradient',
    'steigung': 'gradient',
    'offset': 'offset',
    'verzoegerung': 'delay',
    
    # Measurements
    'drehzahl': 'speed',
    'leistung': 'power',
    'waerme': 'energy',
    'energie': 'energy',
    'durchfluss': 'flow_rate',
    'menge': 'volume',
    
    # Time
    'ferien': 'vacation',
    'urlaub': 'vacation',
    'beginn': 'start',
    'ende': 'end',
    'zeit': 'time',
    'uhrzeit': 'time',
    'datum': 'date',
    'timer': 'timer',
    'zeitprogramm': 'schedule',
    'programm': 'program',
    
    # Operations
    'betriebsstunden': 'operating_hours',
    'stunden': 'hours',
    'starts': 'starts',
    'zyklen': 'cycles',
    
    # States
    'reduziert': 'reduced',
    'normal': 'normal',
    'abschalt': 'off',
    'ein': 'on',
    'aus': 'off',
    'aktiv': 'active',
    'inaktiv': 'inactive',
    
    # Curve
    'kennlinie': 'curve',
    'heizkurve': 'heating_curve',
    'kurve': 'curve',
    
    # Other
    'extern': 'external',
    'intern': 'internal',
    'fernbedienung': 'remote_control',
    'fb': 'remote_control',
    'kennung': 'type',
    'konfi': 'config',
    'sammelstoerung': 'fault',
    'sammel': 'collective',
    'fehler': 'error',
    'stoerung': 'fault',
    'hydraulisch': 'hydraulic',
    'weiche': 'separator',
    'frostschutz': 'frost_protection',
    'frost': 'frost',
    'schaltpunkt': 'switching_point',
    'punkt': 'point',
    'bereich': 'range',
    'max': 'max',
    'min': 'min',
    'standard': 'default',
    # Device qualifiers: drop or normalize GWG noise
    'gwgreset': 'reset',
    'gwg2010': '',
    'gwg': '',
    '2010': '',
}

# Circuit/component abbreviations
COMPONENT_MAP = {
    'a1m1': 'c1',  # Circuit 1
    'm1': 'c1',
    'a1': 'c1',
    'm2': 'c2',    # Circuit 2
    'a2': 'c2',
    'm3': 'c3',    # Circuit 3
    'a3': 'c3',
    'ww': 'hw',    # Hot water
    'ww1': 'hw1',
    'ww2': 'hw2',
    'gwg': 'system',  # Main unit/system
    'gfa': 'ctrl',
    'kts': 'boiler',
    'sts': 'storage',
    'ats': 'outside',
    'vts': 'flow',
    'rts': 'room',
    'agts': 'exhaust',
}

# SM1 can be solar or storage depending on context
def resolve_sm1_component(param_name_lower):
    """Determine if SM1 refers to solar or storage"""
    if any(x in param_name_lower for x in ['solar', 'kollektor', 'pumpe']):
        return 'solar'
    elif any(x in param_name_lower for x in ['speicher', 'storage', 'temperatur']):
        return 'storage'
    else:
        return 'solar'  # Default to solar


def _row_quality_score(row):
    """Compute a quality score for a CSV row to choose the best representative.
    Higher is better: prefers non-Konfi, no variant suffix, and rich value descriptions.
    """
    score = 0
    param = row.get('Parameter', '').split('~')[0]
    plower = param.lower()
    # Prefer non-Konfi
    if 'konfi' not in plower:
        score += 10
    # Prefer without variant suffix (D, _D, numeric)
    if not (
        param.endswith('_D')
        or param.endswith('D')
        or param.endswith('_1')
        or param.endswith('_2')
        or param.endswith('1')
        or param.endswith('2')
    ):
        score += 5
    # Prefer rows with values and descriptions
    values = row.get('Values', '')
    descriptions = row.get('Descriptions', '')
    if values and values != 'NULL':
        score += 2
        vals = [v.strip() for v in values.split(',') if v.strip() != '']
        # Give significant weight to rows with more values (longer/more complete lists)
        score += len(vals) * 2  # More values = much higher score
    if descriptions and descriptions != 'NULL':
        descs = [d.strip() for d in descriptions.split(',') if d.strip() != '']
        # count non-empty descriptions
        score += 3 * min(len(descs), 10)
    # Prefer typed booleans/ints over raw
    t, _s = detect_type_from_values(row)
    if t == "'bool'":
        score += 4
    elif isinstance(t, (int, float)):
        score += 3
    else:
        # 'raw' or others
        score += 0
    return score


def merge_rows_by_values(rows):
    """
    Merge multiple rows into one.
    Prioritizes the row with the most enumeration values (longest/most concrete list).
    """
    if len(rows) <= 1:
        return rows[0] if rows else None
    
    # Find the row with the most enumeration values
    best_row = None
    max_value_count = 0
    
    for row in rows:
        values_raw = row.get('Values', '')
        value_count = 0
        
        if values_raw and values_raw != 'NULL':
            values_list = [v.strip() for v in values_raw.split(',') if v.strip()]
            value_count = len(values_list)
        
        if value_count > max_value_count:
            max_value_count = value_count
            best_row = row
    
    # If no row has values, fall back to quality-based selection
    if best_row is None:
        best_row = select_best_row(rows)
    
    return best_row.copy()

def select_best_row(rows):
    """Select the best representative row among duplicates using quality score."""
    best = None
    best_score = -1
    for r in rows:
        s = _row_quality_score(r)
        if s > best_score:
            best = r
            best_score = s
    return best if best is not None else rows[0]


def filter_config_duplicates(rows):
    """
    Filter out duplicate entries at the same address/length that represent
    the same physical value with different names or config variants.
    
    Duplicates are identified by:
    - Same length and address
    - Similar values/types (both boolean, both same enums, etc.)
    - One has 'Konfi' and other doesn't, OR both end with _D/_1/_2 pattern
    - Or same base name with variant suffixes
    
    Keep: The variant that's clearest (non-Konfi, without _D suffix)
    """
    if len(rows) <= 1:
        return rows
    
    # Check if all rows have same length
    lengths = [row['ByteLength'] for row in rows]
    if len(set(lengths)) > 1:
        # Different lengths = different parameters
        return rows
    
    # Group by base name (normalize names)
    def normalize_name(param):
        """Remove variant suffixes and konfi prefixes"""
        p = param.split('~')[0]  # Remove address
        p_lower = p.lower()
        
        # Remove Konfi prefix/substring
        if p_lower.startswith('konfi'):
            p = p[5:]
            p_lower = p.lower()
        if 'konfi' in p_lower:
            p = p.replace('konfi', '').replace('Konfi', '')
            p_lower = p.lower()
        
        # Remove variant suffixes (_D, _1, _2, D, 1, 2 at end)
        p_base = p
        for suffix in ['_D', '_d', '_1', '_2']:
            if p.endswith(suffix):
                p_base = p[:-len(suffix)]
                break
        else:
            # No _ prefix, check for direct letter suffix
            if p and p[-1] in ['D', 'd', '1', '2']:
                p_base = p[:-1]
        
        return p_base.lower().strip('_')
    
    # Group rows by normalized name
    base_groups = defaultdict(list)
    for row in rows:
        base = normalize_name(row['Parameter'])
        base_groups[base].append(row)
    
    # If all rows normalize to the same name, they're duplicates
    if len(base_groups) == 1:
        # Also verify they have compatible types
        scale_vals = [detect_type_from_values(row)[0] for row in rows]
        
        # If types are mostly same (within 1 row difference), filter duplicates
        from collections import Counter
        scale_counts = Counter(scale_vals)
        if scale_counts.most_common(1)[0][1] >= len(rows) - 1 or len(set(scale_vals)) == 1:
            # Keep the best one: without suffix, prefer non-Konfi
            for row in rows:
                param = row['Parameter'].split('~')[0]
                param_lower = param.lower()
                if 'konfi' not in param_lower and not any(param.endswith(x) for x in ['_D', '_1', '_2', 'd', '1', '2']):
                    return [row]
            
            # All have Konfi or suffix, pick the one without suffix
            for row in rows:
                param = row['Parameter'].split('~')[0]
                if not any(param.endswith(x) for x in ['_D', '_1', '_2', 'd', '1', '2']):
                    return [row]
            
                # All have suffix, pick the best by quality
                return [select_best_row(rows)]
    
    # Different normalized names = different parameters (don't filter)
    return rows


def translate_param_name(param_raw):
    """
    Translate German parameter name to English poll_list name
    Example: BedienPartybetriebM2 -> c2_party_active
    """
    # Extract clean name (before ~)
    param = param_raw.split('~')[0]
    
    # Remove common prefixes
    param = re.sub(r'^(Bedien|Tiefpass|K\w+_Konfi|K\w+_|NRx_)', '', param)
    
    # Convert to lowercase
    param_lower = param.lower()
    
    # Handle SM1 specially
    component = None
    if 'sm1' in param_lower:
        component = resolve_sm1_component(param_lower)
        param_lower = param_lower.replace('sm1', '')
    else:
        # Find component identifiers
        for key, val in COMPONENT_MAP.items():
            if key in param_lower:
                component = val
                param_lower = param_lower.replace(key, '')
                break
    
    # Translate German words to build meaningful name
    words = []
    
    # Special handling for common patterns
    if 'partybetrieb' in param_lower:
        words.append('party')
        param_lower = param_lower.replace('partybetrieb', '')
    elif 'sparbetrieb' in param_lower:
        words.append('economy')
        param_lower = param_lower.replace('sparbetrieb', '')
    elif 'ferienbetrieb' in param_lower:
        words.append('vacation_mode')
        param_lower = param_lower.replace('ferienbetrieb', '')
    elif 'ba_gwg' in param_lower or 'ba_' in param_lower:
        # BA = Betriebsart = Mode
        words.append('mode')
        param_lower = param_lower.replace('ba_gwg', '').replace('ba_', '').replace('ba', '')
    elif 'sommersparschaltschwelle' in param_lower:
        words.append('summer_eco_threshold')
        param_lower = param_lower.replace('sommersparschaltschwelle', '')
    elif 'sommerspar' in param_lower:
        words.append('summer_eco')
        param_lower = param_lower.replace('sommerspar', '')
    elif 'rtsollt' in param_lower or 'rtsoll' in param_lower:
        if 'party' in param_lower:
            words.append('room_setpoint_party')
        elif 'reduziert' in param_lower:
            words.append('room_setpoint_reduced')
        else:
            words.append('room_setpoint')
        param_lower = re.sub(r'(rtsollt|rtsoll|reduziert|party)', '', param_lower)
    elif 'vorlauftemperatur' in param_lower or 'vorlauftemp' in param_lower:
        words.append('flow_temp')
        param_lower = param_lower.replace('vorlauftemperatur', '').replace('vorlauftemp', '')
    elif 'solltemperatur' in param_lower:
        if 'aktuell' in param_lower:
            words.append('setpoint_actual')
        else:
            words.append('setpoint')
        param_lower = param_lower.replace('solltemperatur', '').replace('aktuell', '')
    elif 'aktuellebetriebsart' in param_lower or 'aktuellebetrieb' in param_lower:
        # Handle aktuell + betriebsart/betrieb (mode/operation actual) - feminine "e" ending
        # "actual" goes as suffix since it indicates this is the current/actual value
        words.append('mode' if 'betriebsart' in param_lower else 'operation')
        words.append('actual')
        param_lower = param_lower.replace('aktuellebetriebsart', '').replace('aktuellebetrieb', '').replace('aktuell', '').replace('betriebsart', '').replace('betrieb', '')
    elif 'betriebsstunden' in param_lower:
        words.append('operating_hours')
        param_lower = param_lower.replace('betriebsstunden', '')
    elif 'brennerstarts' in param_lower:
        words.append('burner_starts')
        param_lower = param_lower.replace('brennerstarts', '')
    elif 'solarpumpe' in param_lower:
        words.append('pump_active')
        param_lower = param_lower.replace('solarpumpe', '')
    elif 'pumpe' in param_lower and 'drehzahl' in param_lower:
        words.append('pump_speed')
        param_lower = param_lower.replace('pumpe', '').replace('drehzahl', '')
    elif 'relais' in param_lower:
        words.append('relay')
        param_lower = param_lower.replace('relais', '')
    else:
        # Generic translation - process entire remaining string
        remaining = param_lower
        sorted_trans = sorted(TRANSLATIONS.items(), key=lambda x: len(x[0]), reverse=True)
        
        while remaining:
            matched = False
            for de, en in sorted_trans:
                if remaining.startswith(de):
                    words.append(en)
                    remaining = remaining[len(de):]
                    matched = True
                    break
            
            if not matched:
                if remaining[0] in ['_', '-', '.', ' ']:
                    remaining = remaining[1:]
                else:
                    # Unknown segment - keep as-is but transliterate
                    next_sep_idx = len(remaining)
                    for sep in ['_', '-', ' ']:
                        idx = remaining.find(sep)
                        if idx > 0:
                            next_sep_idx = min(next_sep_idx, idx)
                    
                    if next_sep_idx > 0 and next_sep_idx < len(remaining):
                        segment = remaining[:next_sep_idx]
                        if len(segment) > 2:  # Keep meaningful segments
                            words.append(segment)
                        remaining = remaining[next_sep_idx:]
                    else:
                        # End of string
                        if len(remaining) > 2:
                            words.append(remaining)
                        break
    
    # Build final name
    parts = []
    if component:
        parts.append(component)
    
    # Clean up words
    words = [w for w in words if w and len(w) > 1]
    # Remove duplicates while preserving order
    seen = set()
    words_clean = []
    for w in words:
        if w not in seen:
            words_clean.append(w)
            seen.add(w)
    
    parts.extend(words_clean)
    
    # Create snake_case name
    name = '_'.join(parts)
    
    # Clean up
    name = re.sub(r'_+', '_', name)
    name = name.strip('_')
    
    # Fallback if too short or empty
    if len(name) < 3:
        # Use original param but clean
        name = re.sub(r'^[a-z]+_', '', param_lower)  # Remove prefix
        name = re.sub(r'[^a-z0-9_]', '', name)
        if component:
            name = f"{component}_{name}"
    
    return name


def detect_type_from_values(row):
    """
    Detect better types based on Values/Descriptions
    Returns: (type, signed) or (type, None)
    """
    values = row.get('Values', '')
    descriptions = row.get('Descriptions', '')
    unit = row.get('Unit', '')
    conv = row.get('Conversion', '')
    dtype = row.get('DataType', '')
    param = row.get('Parameter', '').lower()
    
    # Boolean detection
    if values and values != 'NULL':
        vals = [v.strip() for v in values.split(',')]
        descs = [d.strip() for d in descriptions.split(',')] if descriptions != 'NULL' else []
        
        # Check for binary values (0,1 or just 1)
        # If descriptions contain EIN/AUS or ON/OFF, it's boolean
        desc_str = ' '.join(descs).lower()
        binary_keywords = ['aus', 'ein', 'off', 'on', 'ja', 'nein',
                           'yes', 'no', 'inaktiv', 'aktiv']
        is_binary_desc = any(word in desc_str for word in binary_keywords)
        
        if is_binary_desc:
            # Check if values are 0,1 or just single value (0 or 1)
            if len(vals) <= 2 and all(v in ['0', '1'] for v in vals):
                return "'bool'", None
        
        # Check for enum-like values (multiple distinct integer values)
        # If we have more than 2 values OR if descriptions don't suggest boolean
        # treat as unsigned int
        if len(vals) >= 2 and all(v.isdigit() for v in vals):
            # Not a simple on/off boolean, but a mode/state selector
            if not is_binary_desc or len(vals) > 2:
                return 1, False  # unsigned int
        
        # Few values, no clear type -> raw
        if len(vals) <= 10 and all(v.isdigit() for v in vals):
            return "'raw'", None
    
    # Temperature detection (always float with sign)
    if 'temp' in param or 'grad c' in unit.lower():
        if conv == 'Div10':
            return 0.1, True
        elif conv == 'Div100':
            return 0.01, True
    
    # Time detection
    if conv in ['DateTimeBCD', 'DateBCD']:
        return "'vdatetime'", None
    
    # Hour conversion (float, unsigned)
    if conv == 'Sec2Hour':
        return 2.7777778e-4, False
    
    # Integer detection - no conversion, no fraction expected
    # Force integer type for clearly countable values
    countable_keywords = ['starts', 'stunden', 'count', 'nummer',
                          'index', 'stufe', 'level', 'hours',
                          'cycles', 'zyklen']
    if any(x in param for x in countable_keywords):
        return 1, False  # Unsigned integer
    
    if conv == 'NoConversion' and dtype == 'Int':
        # Could be signed integer
        if any(x in param for x in ['offset', 'niveau', 'neigung']):
            return 1, True  # Signed integer
        return 1, False  # Default unsigned
    
    # Standard conversions
    if conv == 'Div10':
        # Check if it's percentage or other integer-like value
        if '%' in unit or 'prozent' in unit.lower():
            return 0.1, False  # Percentage, unsigned
        return 0.1, True  # Temperature or signed value
    elif conv == 'Div100':
        return 0.01, True
    elif conv == 'Mult2':
        return 2, False
    elif conv == 'Mult10':
        return 10, False
    elif 'Byte' in conv:
        return "'raw'", None
    
    # Based on datatype
    if dtype == 'Binary':
        return "'raw'", None
    elif dtype == 'DateTime':
        return "'vdatetime'", None
    elif dtype == 'Float':
        # Check for percentage or other unsigned float
        if '%' in unit or 'prozent' in unit.lower():
            return 0.1, False
        return 0.1, True
    elif dtype == 'Int':
        # Integer type - no scaling
        return 1, False
    elif dtype == 'VarChar' and values != 'NULL':
        return "'raw'", None
    else:
        return 1, False


def get_max_length_for_address(rows, all_addresses=None):
    """
    For multi-value addresses, find maximum safe length to read.
    Uses distance to next address as the safe maximum.
    """
    # Check distance to next address
    if all_addresses:
        current_addr = rows[0]['Address']
        try:
            current_int = int(current_addr, 16)
            # Find next address - convert all to int for comparison
            addr_ints = sorted([int(a, 16) for a in all_addresses])
            next_addr_int = None
            for a in addr_ints:
                if a > current_int:
                    next_addr_int = a
                    break
            
            
            if next_addr_int:
                distance = next_addr_int - current_int
                # Distance to next address is the safe maximum
                return distance
        except Exception as e:
            pass
    
    # Fallback: use maximum byte length from rows
    max_bytes = 0
    for row in rows:
        try:
            length = int(row['ByteLength'])
            max_bytes = max(max_bytes, length)
        except:
            pass
    
    return max_bytes


def make_telnet_command(row, is_multi=False, max_len=None):
    """Generate telnet read command"""
    addr = row['Address']
    length = max_len if is_multi else row['ByteLength']
    scale, signed = detect_type_from_values(row)
    
    if isinstance(scale, str):
        return f"read;{addr};{length};{scale}"
    elif signed is None:
        return f"read;{addr};{length};{scale}"
    else:
        signed_str = "true" if signed else "false"
        return f"read;{addr};{length};{scale};{signed_str}"


def make_poll_entry(name, row, byte_offset=0):
    """Generate poll_list tuple entry"""
    addr = row['Address']
    length = row['ByteLength']
    scale, signed = detect_type_from_values(row)
    
    # Add byte offset if needed (for subsequent entries at same address)
    if byte_offset > 0:
        # Check if this already has a ByteBit filter (like 'b:12:13')
        if isinstance(scale, str) and scale.startswith("'b:") and ':' in scale[3:]:
            # Already has ByteBit filter, don't add offset
            pass
        else:
            # Add byte offset: we need to read more bytes and use ByteBit notation
            # Total length to read = offset + this entry's length
            total_length = byte_offset + int(length)
            
            if isinstance(scale, str) and scale in ("'bool'", "'raw'"):
                # For bool/raw, just add the byte position
                return f'("{name}", {addr}, {total_length}, \'b:{byte_offset}\', {scale})'
            elif isinstance(scale, str):
                # For other string types, add byte position
                if signed is None:
                    return f'("{name}", {addr}, {total_length}, \'b:{byte_offset}\', {scale})'
                else:
                    return f'("{name}", {addr}, {total_length}, \'b:{byte_offset}\', {scale}, {signed})'
            else:
                # Numeric scale - for multi-byte values, need to specify byte range
                if int(length) > 1:
                    # Multi-byte value, use byte range
                    byte_end = byte_offset + int(length) - 1
                    if signed is None or signed == False:
                        return f'("{name}", {addr}, {total_length}, \'b:{byte_offset}:{byte_end}\', {scale})'
                    else:
                        return f'("{name}", {addr}, {total_length}, \'b:{byte_offset}:{byte_end}\', {scale}, {signed})'
                else:
                    # Single byte value
                    if signed is None or signed == False:
                        return f'("{name}", {addr}, {total_length}, \'b:{byte_offset}\', {scale})'
                    else:
                        return f'("{name}", {addr}, {total_length}, \'b:{byte_offset}\', {scale}, {signed})'
    
    if signed is None:
        return f'("{name}", {addr}, {length}, {scale})'
    else:
        return f'("{name}", {addr}, {length}, {scale}, {signed})'


def get_german_description(row):
    """Extract German description from parameter name and values"""
    param = row['Parameter'].split('~')[0]
    
    # Add value descriptions if available
    desc_parts = [param]
    
    if row.get('Unit') and row['Unit'] != 'NULL':
        unit = row['Unit'].replace('ecnUnit.', '')
        desc_parts.append(f"[{unit}]")
    
    return ' '.join(desc_parts)


def categorize_by_address(addr_hex, param_name):
    """Improved categorization"""
    try:
        addr_int = int(addr_hex, 16)
    except ValueError:
        return 'Sonstiges'
    
    param_lower = param_name.lower()
    
    # System
    if addr_int < 0x0100:
        return 'System und Identifikation'
    
    # Temperatures
    if any(x in param_lower for x in ['temp', '_ts', 'rts', 'kts', 'sts', 'vts', 'ats', 'agts']):
        return 'Temperaturen'
    
    # Circuits by address range
    if 0x2000 <= addr_int < 0x3000:
        return 'Heizkreis 1 (M1)'
    elif 0x3000 <= addr_int < 0x4000:
        return 'Heizkreis 2 (M2)'
    elif 0x4000 <= addr_int < 0x5000:
        return 'Heizkreis 3 (M3)'
    
    # Hot water
    if 'ww' in param_lower or 'warmwasser' in param_lower or 0x6000 <= addr_int < 0x7000:
        return 'Warmwasser'
    
    # Solar
    if 'solar' in param_lower or 'sm1' in param_lower or 'kollektor' in param_lower:
        return 'Solar'
    
    # Burner
    if 'brenner' in param_lower or addr_int in [0x0886, 0x088A, 0x08A7]:
        return 'Brenner'
    
    # Pumps
    if 'pumpe' in param_lower or 'relais' in param_lower:
        return 'Pumpen und Relais'
    
    # Errors
    if 'fehler' in param_lower or 'error' in param_lower or 'stoerung' in param_lower:
        return 'Fehler und Störungen'
    
    # Operation
    if any(x in param_lower for x in ['bedien', 'party', 'spar', 'betrieb']):
        return 'Bedienung und Betriebsart'
    
    # Vacation
    if 'ferien' in param_lower:
        return 'Ferienprogramm'
    
    # External
    if 'ea1' in param_lower or 'am1' in param_lower or 'extern' in param_lower:
        return 'Externe Module'
    
    # System
    if any(x in param_lower for x in ['uhrzeit', 'ventil', 'ident', 'kennung']):
        return 'System und Identifikation'
    
    return 'Sonstiges'


def main():
    print("Enhanced Documentation Generator")
    print("=" * 60)
    
    # Load CSV
    print("\n1. Loading CSV data...")
    data = []
    with open('VScotHO1_72.CSV', 'r', encoding='latin-1') as f:
        reader = csv.DictReader(f, delimiter=';')
        for row in reader:
            # Fix known encoding issues in CSV (corrupted German umlauts)
            for key in row:
                if row[key]:
                    # Replace corrupted bytes with correct German characters
                    row[key] = row[key].replace('\x9f', 'ü').replace('\x9a', 'ö')
            data.append(row)
    
    print(f"   Loaded {len(data)} rows")
    
    # Filter and group
    print("\n2. Filtering and grouping...")
    
    # First, collect ALL valid addresses for distance calculation
    all_addresses = set()
    for row in data:
        try:
            addr = row['Address']
            int(addr, 16)  # Validate
            all_addresses.add(addr)
        except (ValueError, KeyError):
            pass
    
    # Now filter and group for documentation
    grouped = defaultdict(list)
    for row in data:
        param = row['Parameter']
        
        # Skip unwanted
        if any(skip in param for skip in [
            'VSKO_', 'Codierstecker', 'SWIndex', 'HWIndex',
            'Software_Index', 'Sachnummer_GWG', 'KM_Error', 'RF_', 'Neptun'
        ]):
            continue
        
        addr = row['Address']
        
        # Skip invalid addresses
        try:
            int(addr, 16)
        except ValueError:
            continue
        
        grouped[addr].append(row)
    
    print(f"   Grouped into {len(grouped)} addresses (from {len(all_addresses)} total)")
    
    # Categorize
    print("\n3. Categorizing...")
    categories = {}
    for addr, rows in grouped.items():
        # Use the first row's categorization for all rows at this address (ensures same address stays together)
        cat = categorize_by_address(addr, rows[0]['Parameter'])
        if cat not in categories:
            categories[cat] = {}
        if addr not in categories[cat]:
            categories[cat][addr] = []
        categories[cat][addr].extend(rows)
    
    sorted_cats = [
        'System und Identifikation',
        'Temperaturen',
        'Heizkreis 1 (M1)',
        'Heizkreis 2 (M2)',
        'Heizkreis 3 (M3)',
        'Warmwasser',
        'Solar',
        'Brenner',
        'Pumpen und Relais',
        'Bedienung und Betriebsart',
        'Ferienprogramm',
        'Externe Module',
        'Fehler und Störungen',
        'Sonstiges'
    ]
    
    print(f"   Created {len([c for c in sorted_cats if c in categories])} categories")
    
    # Generate enhanced documentation
    print("\n4. Generating enhanced VIESSMANN_ADDRESSES.md...")
    
    with open('VIESSMANN_ADDRESSES.md', 'w', encoding='utf-8') as f:
        f.write('# Viessmann VScotHO1_72 - Adressen-Dokumentation\n\n')
        f.write('Automatisch generierte Dokumentation mit optimierten Typen und Namen.\n\n')
        f.write('## Inhaltsverzeichnis\n\n')
        
        # TOC
        for cat in sorted_cats:
            if cat in categories:
                anchor = cat.lower().replace(' ', '-').replace('ä', 'ae').replace('ö', 'oe')
                anchor = anchor.replace('ü', 'ue').replace('(', '').replace(')', '').replace('ß', 'ss')
                f.write(f'- [{cat}](#{anchor})\n')
        
        f.write('\n---\n\n')
        
        # Categories
        for cat in sorted_cats:
            if cat not in categories:
                continue
            
            f.write(f'## {cat}\n\n')
            
            for addr in sorted(categories[cat].keys(), key=lambda x: int(x, 16)):
                rows = categories[cat][addr]
                
                # Filter out config duplicates
                rows = filter_config_duplicates(rows)
                
                # If single-byte or 2-byte address still has multiple rows, collapse to merged one
                max_len = get_max_length_for_address(rows, all_addresses)
                if len(rows) > 1 and max_len <= 2:
                    # Merge all rows, combining enumeration values from all variants
                    merged_row = merge_rows_by_values(rows)
                    rows = [merged_row]
                
                f.write(f'### Adresse `{addr}` (dezimal: {int(addr, 16)})\n\n')
                
                # Multi-value warning only if more than 2 bytes may be read
                if len(rows) > 1 and max_len > 2:
                    f.write(f'⚠️ **Mehrere Werte an dieser Adresse** (max. {max_len} Bytes lesbar)\n\n')
                    f.write('```bash\n')
                    f.write(f"read;{addr};{max_len};'raw'\n")
                    f.write('```\n\n')
                
                # Track byte offset for documentation entries
                doc_byte_offset = 0
                for i, row in enumerate(rows):
                    # German description
                    german_desc = get_german_description(row)
                    f.write(f'#### {i+1}. {german_desc}\n\n')
                    
                    # Special note for addresses with multiple parameters where specific bytes are needed
                    # e.g., 0x2500 and 0x3500 need bytes up to 13, room setpoint is at bytes 12-13
                    if addr in ['0x2500', '0x3500'] and 'Raumsolltemperatur' in row['Parameter']:
                        circuit = 'c1' if addr == '0x2500' else 'c2'
                        f.write('ℹ️ **Hinweis:** Diese Adresse enthält mehrere Werte. '
                                'Die Raumsolltemperatur befindet sich an Bytes 12-13 (0-basiert).\n\n')
                        f.write('**Empfohlener Poll-List Eintrag mit ByteBit-Filter:**\n\n')
                        f.write('```python\n')
                        en_name = f'{circuit}_temp_room_setpoint_actual'
                        f.write(f'("{en_name}", {addr}, 14, \'b:12:13\', 0.1, True),\n')
                        f.write('```\n\n')
                        f.write('**Beispiel:** Raw-Daten `...01b400...` an Bytes 12-13 → '
                                '0xB400 = 180 (little endian) → 180 × 0.1 = 18.0°C\n\n')
                    
                    # Info table
                    f.write('| Eigenschaft | Wert |\n')
                    f.write('|-------------|------|\n')
                    f.write(f'| Adresse | `{addr}` ({int(addr, 16)} dezimal) |\n')
                    f.write(f'| Länge | {row["ByteLength"]} Byte(s) |\n')
                    f.write(f'| Lesen/Schreiben | {row["ReadWrite"]} |\n')
                    
                    scale, signed = detect_type_from_values(row)
                    if isinstance(scale, str):
                        f.write(f'| Typ | {scale} |\n')
                    elif signed:
                        f.write('| Typ | Float (signed) |\n')
                        f.write(f'| Skalierung | {scale} |\n')
                    else:
                        f.write('| Typ | Integer |\n')
                        f.write(f'| Skalierung | {scale} |\n')
                    
                    if row['Unit'] and row['Unit'] != 'NULL':
                        unit_clean = row['Unit'].replace('ecnUnit.', '')
                        f.write(f'| Einheit | {unit_clean} |\n')
                    
                    f.write('\n')
                    
                    # Value mappings (enhanced boolean handling: add implicit 0/1)
                    scale_map, _signed_map = detect_type_from_values(row)
                    values_raw = row['Values'] if row.get('Values') else ''
                    descriptions_raw = row['Descriptions'] if row.get('Descriptions') else ''
                    values_list = []
                    if values_raw and values_raw != 'NULL':
                        values_list = [v.strip() for v in values_raw.split(',')]
                    desc_list = []
                    if descriptions_raw and descriptions_raw != 'NULL':
                        desc_list = [d.strip() for d in descriptions_raw.split(',')]

                    # Always print for booleans, even if CSV lacks full 0/1 values
                    if scale_map == "'bool'":
                        f.write('**Mögliche Werte:**\n\n')
                        # Infer descriptions for 0/1 from known keywords
                        descs_lower = ' '.join(desc_list).lower()
                        false_desc = None
                        true_desc = None
                        # AUS/OFF/NEIN -> 0
                        if any(k in descs_lower for k in ['aus', 'off', 'nein']):
                            false_desc = 'AUS'
                        # EIN/ON/JA -> 1
                        if any(k in descs_lower for k in ['ein', 'on', 'ja']):
                            true_desc = 'EIN'
                        # inaktiv/aktiv pair
                        if any(k in descs_lower for k in ['inaktiv']) and false_desc is None:
                            false_desc = 'inaktiv'
                        if any(k in descs_lower for k in ['aktiv']) and true_desc is None:
                            true_desc = 'aktiv'

                        # Defaults if one side missing
                        if false_desc is None and true_desc is not None:
                            false_desc = 'AUS' if true_desc.upper() == 'EIN' else 'inaktiv'
                        if true_desc is None and false_desc is not None:
                            true_desc = 'EIN' if false_desc.upper() == 'AUS' else 'aktiv'

                        # Print both 0 and 1 entries
                        f.write('- `0`' + (f' = {false_desc}\n' if false_desc else '\n'))
                        f.write('- `1`' + (f' = {true_desc}\n' if true_desc else '\n'))
                        f.write('\n')
                    else:
                        if values_list:
                            f.write('**Mögliche Werte:**\n\n')
                            for j, val in enumerate(values_list):
                                desc = desc_list[j] if j < len(desc_list) else ''
                                if desc:
                                    f.write(f'- `{val}` = {desc}\n')
                                else:
                                    f.write(f'- `{val}`\n')
                            f.write('\n')
                    
                    # English poll_list name (append _active for booleans)
                    en_name = translate_param_name(row['Parameter'])
                    scale_for_name, _signed_for_name = detect_type_from_values(row)
                    if scale_for_name == "'bool'":
                        if not any(en_name.endswith(x) for x in ['_active', '_on', '_off', '_enabled', '_disabled']):
                            en_name = en_name + '_active'
                    # Add system_ prefix for system identifiers
                    if cat == 'System und Identifikation' and not en_name.startswith(('system_', 'ctrl_', 'nvo')):
                        en_name = f'system_{en_name}'
                    
                    # Poll list entry - use ByteBit filter for special addresses
                    if addr in ['0x2500', '0x3500'] and 'Raumsolltemperatur' in row['Parameter']:
                        # Skip the standard poll entry, already shown above with ByteBit filter
                        pass
                    else:
                        # Generate poll entry with byte offset for subsequent entries at same address
                        poll_entry = make_poll_entry(en_name, row, doc_byte_offset)
                        f.write('**Poll-List Eintrag:**\n\n')
                        f.write('```python\n')
                        f.write(f'{poll_entry},\n')
                        f.write('```\n\n')
                    
                    # Telnet command - use ByteBit format for special addresses with room setpoint
                    if addr in ['0x2500', '0x3500'] and 'Raumsolltemperatur' in row['Parameter']:
                        # Use the ByteBit format that matches the recommended poll entry
                        f.write('**Telnet-Lesebefehl:**\n\n')
                        f.write('```bash\n')
                        f.write(f"read;{addr};14;'b:12:13';0.1;true\n")
                        f.write('```\n\n')
                    else:
                        # Generate telnet command matching the poll entry format
                        if doc_byte_offset > 0:
                            # Entry has byte offset, use ByteBit format in telnet command
                            scale, signed = detect_type_from_values(row)
                            length = int(row['ByteLength'])
                            total_length = doc_byte_offset + length
                            
                            if isinstance(scale, str) and scale in ("'bool'", "'raw'"):
                                telnet_cmd = f"read;{addr};{total_length};'b:{doc_byte_offset}';{scale}"
                            elif isinstance(scale, str):
                                if signed is None:
                                    telnet_cmd = f"read;{addr};{total_length};'b:{doc_byte_offset}';{scale}"
                                else:
                                    signed_str = "true" if signed else "false"
                                    telnet_cmd = f"read;{addr};{total_length};'b:{doc_byte_offset}';{scale};{signed_str}"
                            else:
                                # Numeric scale with byte offset
                                if length > 1:
                                    byte_end = doc_byte_offset + length - 1
                                    signed_str = "true" if signed else "false"
                                    telnet_cmd = f"read;{addr};{total_length};'b:{doc_byte_offset}:{byte_end}';{scale};{signed_str}"
                                else:
                                    signed_str = "true" if signed else "false"
                                    telnet_cmd = f"read;{addr};{total_length};'b:{doc_byte_offset}';{scale};{signed_str}"
                        else:
                            # No byte offset, use standard format
                            telnet_cmd = make_telnet_command(row, False, None)
                        
                        f.write('**Telnet-Lesebefehl:**\n\n')
                        f.write('```bash\n')
                        f.write(f'{telnet_cmd}\n')
                        f.write('```\n\n')
                    
                    # Update byte offset for next entry
                    if i < len(rows) - 1:
                        try:
                            doc_byte_offset += int(row['ByteLength'])
                        except:
                            pass
                    
                    f.write('---\n\n')
    
    print("   ✓ Created VIESSMANN_ADDRESSES.md")
    
    # Generate enhanced poll_list_complete.py
    print("\n5. Generating enhanced poll_list_complete.py...")
    
    # Track used names to avoid duplicates
    used_names = {}
    
    with open('poll_list_complete.py', 'w', encoding='utf-8') as f:
        f.write('"""\n')
        f.write('Complete Polling List for Viessmann VScotHO1_72\n')
        f.write('Enhanced with better types and English names\n')
        f.write('"""\n\n')
        
        f.write('poll_interval = 10\n\n')
        f.write('poll_items = [\n')
        
        for cat in sorted_cats:
            if cat not in categories:
                continue
            
            f.write(f'\n    # ===== {cat} =====\n')
            
            for addr in sorted(categories[cat].keys(), key=lambda x: int(x, 16)):
                rows = categories[cat][addr]
                
                # Filter out config duplicates
                rows = filter_config_duplicates(rows)
                
                # Collapse 1-byte and 2-byte duplicates to merged row
                max_len = get_max_length_for_address(rows, all_addresses)
                if len(rows) > 1 and max_len <= 2:
                    merged_row = merge_rows_by_values(rows)
                    rows = [merged_row]
                
                if len(rows) > 1 and max_len > 2:
                    f.write(f'    # Multiple values at {addr}:\n')
                
                # Track byte offset for multiple entries at same address
                byte_offset = 0
                for row_idx, row in enumerate(rows):
                    # Special handling for Raumsolltemperatur entries - use ByteBit filter
                    if addr in ['0x2500', '0x3500', '0x4500'] and 'Raumsolltemperatur' in row['Parameter']:
                        circuit = 'c1' if addr == '0x2500' else ('c2' if addr == '0x3500' else 'c3')
                        en_name = f'{circuit}_temp_room_setpoint_actual'
                        german_desc = get_german_description(row)
                        f.write(f'    # {german_desc}\n')
                        # Use the well-tested ByteBit format - 14 bytes covers up to byte 13
                        f.write(f'    ("{en_name}", {addr}, 14, \'b:12:13\', 0.1, True),\n')
                        used_names[en_name] = addr
                        # Don't update byte_offset for Raumsolltemperatur
                        continue
                    
                    en_name = translate_param_name(row['Parameter'])
                    
                    # Add _active suffix for boolean values
                    scale, signed = detect_type_from_values(row)
                    if scale == "'bool'":
                        # Add _active suffix if not already present
                        if not any(en_name.endswith(x) for x in ['_active', '_on', '_off', '_enabled', '_disabled']):
                            en_name = en_name + '_active'
                    # Add system_ prefix for system identifiers
                    if cat == 'System und Identifikation' and not en_name.startswith(('system_', 'ctrl_', 'nvo')):
                        en_name = f'system_{en_name}'
                    
                    german_desc = get_german_description(row)
                    
                    # Handle duplicate names
                    if en_name in used_names:
                        # Add address suffix to make unique
                        addr_suffix = addr.replace('0x', '')
                        en_name_unique = f"{en_name}_{addr_suffix}"
                        f.write(f'    # {german_desc} [Duplicate name, using {en_name_unique}]\n')
                        en_name = en_name_unique
                    else:
                        f.write(f'    # {german_desc}\n')
                    
                    used_names[en_name] = addr
                    
                    # Generate poll entry with byte offset for subsequent entries
                    poll_entry = make_poll_entry(en_name, row, byte_offset)
                    f.write(f'    {poll_entry},\n')
                    
                    # Update byte offset for next entry at this address
                    if row_idx < len(rows) - 1:
                        try:
                            byte_offset += int(row['ByteLength'])
                        except:
                            pass
        
        f.write(']\n')
    
    print("   ✓ Created poll_list_complete.py")
    
    # Summary
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"Categories: {len([c for c in sorted_cats if c in categories])}")
    print(f"Addresses: {len(grouped)}")
    print(f"Parameters: {sum(len(addrs) for addrs in categories.values())}")
    print("\nEnhancements:")
    print("  ✓ Better type detection (bool, etc.)")
    print("  ✓ German descriptions + English poll names")
    print("  ✓ Smart name translation")
    print("  ✓ Correct multi-value address lengths")
    print("  ✓ Clean copy-paste code blocks")
    print("=" * 60)


if __name__ == '__main__':
    main()
