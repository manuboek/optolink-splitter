#!/usr/bin/env python3
"""
Script to create:
1. Markdown documentation from CSV
2. Complete poll_list.py with all entries
3. Test script to verify addresses via telnet
"""

import csv
import json
from collections import defaultdict


def get_scale_type(row):
    """Convert CSV conversion info to poll_list scale/type"""
    conv = row['Conversion']
    dtype = row['DataType']
    
    if conv == 'NoConversion' and dtype == 'VarChar':
        values = row.get('Values', '')
        if values and values != 'NULL':
            return "'raw'", None  # Enum-like value
        return 1, False
    elif conv == 'Div10':
        return 0.1, True
    elif conv == 'Div100':
        return 0.01, True
    elif conv == 'Sec2Hour':
        return 2.7777778e-4, False  # 1/3600
    elif conv == 'DateTimeBCD' or conv == 'DateBCD':
        return "'vdatetime'", None
    elif conv == 'NoConversion' and dtype == 'Binary':
        return "'raw'", None
    elif conv == 'NoConversion' and dtype == 'DateTime':
        return "'vdatetime'", None
    elif conv == 'Mult2':
        return 2, False
    elif conv == 'Mult10':
        return 10, False
    elif conv == 'MultOffset':
        return 1, False
    elif 'Byte' in conv:
        return "'raw'", None
    else:
        # Default
        if dtype == 'Float':
            return 0.1, True
        else:
            return 1, False


def make_telnet_command(row):
    """Generate telnet read command"""
    addr = row['Address']
    length = row['ByteLength']
    scale, signed = get_scale_type(row)
    
    if isinstance(scale, str):
        return f"read;{addr};{length};{scale}"
    elif signed is None:
        return f"read;{addr};{length};{scale}"
    else:
        signed_str = "true" if signed else "false"
        return f"read;{addr};{length};{scale};{signed_str}"


def make_poll_entry(name, row):
    """Generate poll_list tuple entry"""
    addr = row['Address']
    length = row['ByteLength']
    scale, signed = get_scale_type(row)
    
    if signed is None:
        return f'    ("{name}", {addr}, {length}, {scale}),'
    else:
        return f'    ("{name}", {addr}, {length}, {scale}, {signed}),'


def clean_param_name(param):
    """Clean parameter name for use as variable name"""
    # Extract the readable part before ~
    if '~' in param:
        param = param.split('~')[0]
    
    # Replace/remove problematic characters
    param = param.replace('_', '_')
    param = param.replace('-', '_')
    param = param.lower()
    
    return param


def categorize_param(param_name, addr_hex):
    """Categorize parameter based on name and address"""
    # Skip invalid addresses
    try:
        addr_int = int(addr_hex, 16)
    except ValueError:
        return 'Sonstiges'
    
    # System information
    if addr_int < 0x0100:
        return 'System und Identifikation'
    
    # Temperatures
    if any(x in param_name for x in ['Temperatur', 'Temp', '_TS', 'RTS', 'KTS', 'STS', 'VTS', 'ATS', 'AGTS', 'VLTS']):
        return 'Temperaturen'
    
    # Heating circuits based on address range
    if 0x2000 <= addr_int < 0x3000:
        return 'Heizkreis 1 (M1)'
    elif 0x3000 <= addr_int < 0x4000:
        return 'Heizkreis 2 (M2)'
    elif 0x4000 <= addr_int < 0x5000:
        return 'Heizkreis 3 (M3)'
    
    # Hot water
    if 'WW' in param_name or 0x6000 <= addr_int < 0x7000:
        return 'Warmwasser'
    
    # Solar
    if 'Solar' in param_name or 'SM1' in param_name or 'Solarpumpe' in param_name:
        return 'Solar'
    
    # Burner
    if 'Brenner' in param_name or addr_int in [0x0886, 0x088A, 0x08A7]:
        return 'Brenner'
    
    # Pumps and relays
    if 'Pumpe' in param_name or 'Relais' in param_name:
        return 'Pumpen und Relais'
    
    # Errors
    if 'Fehler' in param_name or 'Error' in param_name or 'AE_' in param_name:
        return 'Fehler und Störungen'
    
    # Operation/Control
    if 'Bedien' in param_name or 'Party' in param_name or 'Spar' in param_name or 'Betrieb' in param_name:
        return 'Bedienung und Betriebsart'
    
    # Holiday
    if 'Ferien' in param_name:
        return 'Ferienprogramm'
    
    # External modules
    if 'EA1' in param_name or 'AM1' in param_name or 'Extern' in param_name:
        return 'Externe Module'
    
    # System and valve
    if 'Uhrzeit' in param_name or 'Umschaltventil' in param_name or 'SystemIdent' in param_name or 'Kennung' in param_name:
        return 'System und Identifikation'
    
    return 'Sonstiges'


def main():
    print("Reading CSV file...")
    
    # Parse CSV
    data = []
    with open('VScotHO1_72.CSV', 'r', encoding='latin-1') as f:
        reader = csv.DictReader(f, delimiter=';')
        for row in reader:
            data.append(row)
    
    print(f"Total CSV rows: {len(data)}")
    
    # Filter and group by address
    grouped = defaultdict(list)
    for row in data:
        param_name = row['Parameter']
        
        # Skip technical/uninteresting entries
        if any(skip in param_name for skip in [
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
    
    print(f"Filtered addresses: {len(grouped)}")
    
    # Categorize
    categories = {}
    for addr, rows in grouped.items():
        for row in rows:
            cat = categorize_param(row['Parameter'], addr)
            if cat not in categories:
                categories[cat] = {}
            if addr not in categories[cat]:
                categories[cat][addr] = []
            categories[cat][addr].append(row)
    
    # Sort categories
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
    
    # ========================================
    # 1. CREATE MARKDOWN DOCUMENTATION
    # ========================================
    print("\nCreating Markdown documentation...")
    
    with open('VIESSMANN_ADDRESSES.md', 'w', encoding='utf-8') as f:
        f.write('# Viessmann VScotHO1_72 - Adressen-Dokumentation\n\n')
        f.write('Automatisch generierte Dokumentation aller verfügbaren Optolink-Adressen.\n\n')
        f.write('## Inhaltsverzeichnis\n\n')
        
        # TOC
        for cat in sorted_cats:
            if cat in categories:
                f.write(f'- [{cat}](#{cat.lower().replace(" ", "-").replace("ä", "a").replace("ö", "o").replace("ü", "u").replace("(", "").replace(")", "").replace("ß", "ss")})\n')
        
        f.write('\n---\n\n')
        
        # Categories
        for cat in sorted_cats:
            if cat not in categories:
                continue
            
            f.write(f'## {cat}\n\n')
            
            # Group addresses in this category
            for addr in sorted(categories[cat].keys(), key=lambda x: int(x, 16)):
                rows = categories[cat][addr]
                
                f.write(f'### Adresse `{addr}` (dezimal: {int(addr, 16)})\n\n')
                
                # If multiple values at same address
                if len(rows) > 1:
                    f.write(f'⚠️ **Mehrere Werte an dieser Adresse** (Bytes müssen aufgeteilt werden)\n\n')
                
                for i, row in enumerate(rows):
                    param = row['Parameter']
                    if '~' in param:
                        param_clean = param.split('~')[0]
                    else:
                        param_clean = param
                    
                    f.write(f'#### {i+1}. {param_clean}\n\n')
                    
                    # Info table
                    f.write('| Eigenschaft | Wert |\n')
                    f.write('|-------------|------|\n')
                    f.write(f'| Parameter | `{param}` |\n')
                    f.write(f'| Adresse | `{addr}` ({int(addr, 16)} dezimal) |\n')
                    f.write(f'| Länge | {row["ByteLength"]} Byte(s) |\n')
                    f.write(f'| Datentyp | {row["DataType"]} |\n')
                    f.write(f'| Konvertierung | {row["Conversion"]} |\n')
                    f.write(f'| Lesen/Schreiben | {row["ReadWrite"]} |\n')
                    
                    if row['Unit'] and row['Unit'] != 'NULL':
                        unit_clean = row['Unit'].replace('ecnUnit.', '')
                        f.write(f'| Einheit | {unit_clean} |\n')
                    
                    # Value mappings
                    if row['Values'] and row['Values'] != 'NULL':
                        values = row['Values'].split(',')
                        descriptions = row['Descriptions'].split(',') if row['Descriptions'] != 'NULL' else []
                        
                        f.write('\n**Mögliche Werte:**\n\n')
                        for j, val in enumerate(values):
                            desc = descriptions[j] if j < len(descriptions) else ''
                            if desc:
                                f.write(f'- `{val}` = {desc}\n')
                            else:
                                f.write(f'- `{val}`\n')
                    
                    f.write('\n**Beispiel-Kommandos:**\n\n')
                    
                    # Poll list entry
                    var_name = clean_param_name(param)
                    poll_entry = make_poll_entry(var_name, row)
                    f.write('```python\n')
                    f.write('# poll_list.py Eintrag:\n')
                    f.write(f'{poll_entry}\n')
                    f.write('```\n\n')
                    
                    # Telnet command
                    telnet_cmd = make_telnet_command(row)
                    f.write('```bash\n')
                    f.write('# Telnet Lesebefehl:\n')
                    f.write(f'{telnet_cmd}\n')
                    f.write('```\n\n')
                    
                    # Raw read for multi-value addresses
                    if len(rows) > 1 and i == 0:
                        f.write('```bash\n')
                        f.write('# Raw-Lesen um alle Werte zu sehen:\n')
                        f.write(f'read;{addr};{row["ByteLength"]};\'raw\'\n')
                        f.write('```\n\n')
                    
                    f.write('---\n\n')
    
    print("✓ Created VIESSMANN_ADDRESSES.md")
    
    # ========================================
    # 2. CREATE COMPLETE POLL LIST
    # ========================================
    print("\nCreating complete poll_list_complete.py...")
    
    with open('poll_list_complete.py', 'w', encoding='utf-8') as f:
        f.write('"""\n')
        f.write('Complete Polling List for Viessmann VScotHO1_72\n')
        f.write('Automatically generated from VScotHO1_72.CSV\n\n')
        f.write('This file contains ALL available datapoints (excluding technical configuration).\n')
        f.write('Use poll_list.py for a curated selection of important values.\n')
        f.write('"""\n\n')
        
        f.write('poll_interval = 10  # Polling interval in seconds\n\n')
        f.write('poll_items = [\n')
        
        for cat in sorted_cats:
            if cat not in categories:
                continue
            
            f.write(f'\n    # ===== {cat} =====\n')
            
            for addr in sorted(categories[cat].keys(), key=lambda x: int(x, 16)):
                rows = categories[cat][addr]
                
                if len(rows) > 1:
                    f.write(f'\n    # Multiple values at address {addr}:\n')
                
                for row in rows:
                    param = row['Parameter']
                    var_name = clean_param_name(param)
                    
                    # Add comment with description
                    if row['Unit'] and row['Unit'] != 'NULL':
                        unit_clean = row['Unit'].replace('ecnUnit.', '')
                        f.write(f'    # {param} [{unit_clean}]\n')
                    else:
                        f.write(f'    # {param}\n')
                    
                    poll_entry = make_poll_entry(var_name, row)
                    f.write(f'{poll_entry}\n')
        
        f.write(']\n')
    
    print("✓ Created poll_list_complete.py")
    
    # ========================================
    # 3. CREATE TEST SCRIPT
    # ========================================
    print("\nCreating test_addresses.py...")
    
    with open('test_addresses.py', 'w', encoding='utf-8') as f:
        f.write('#!/usr/bin/env python3\n')
        f.write('"""\n')
        f.write('Test script to verify Viessmann addresses via telnet\n')
        f.write('Usage: python3 test_addresses.py <host> <port> [category]\n')
        f.write('Example: python3 test_addresses.py BoekArc 65234 Temperaturen\n')
        f.write('"""\n\n')
        
        f.write('import socket\n')
        f.write('import time\n')
        f.write('import sys\n')
        f.write('import json\n\n')
        
        f.write('# Address test data\n')
        f.write('TEST_DATA = {\n')
        
        for cat in sorted_cats:
            if cat not in categories:
                continue
            
            f.write(f'    "{cat}": [\n')
            
            for addr in sorted(categories[cat].keys(), key=lambda x: int(x, 16)):
                rows = categories[cat][addr]
                for row in rows:
                    param = row['Parameter'].split('~')[0] if '~' in row['Parameter'] else row['Parameter']
                    cmd = make_telnet_command(row)
                    
                    f.write('        {\n')
                    f.write(f'            "name": "{param}",\n')
                    f.write(f'            "address": "{addr}",\n')
                    f.write(f'            "command": "{cmd}"\n')
                    f.write('        },\n')
            
            f.write('    ],\n')
        
        f.write('}\n\n')
        
        f.write('''
def send_command(sock, command):
    """Send command and receive response"""
    sock.sendall((command + "\\n").encode())
    time.sleep(0.3)  # Wait for response
    
    response = ""
    sock.settimeout(2.0)
    try:
        while True:
            chunk = sock.recv(4096).decode()
            if not chunk:
                break
            response += chunk
            if "\\n" in chunk:
                break
    except socket.timeout:
        pass
    
    return response.strip()


def test_category(host, port, category=None):
    """Test addresses in a category"""
    
    categories_to_test = [category] if category else TEST_DATA.keys()
    
    results = {}
    total = 0
    success = 0
    errors = 0
    
    for cat in categories_to_test:
        if cat not in TEST_DATA:
            print(f"Unknown category: {cat}")
            print(f"Available categories: {', '.join(TEST_DATA.keys())}")
            continue
        
        print(f"\\n{'='*60}")
        print(f"Testing category: {cat}")
        print(f"{'='*60}\\n")
        
        results[cat] = []
        
        for test in TEST_DATA[cat]:
            total += 1
            name = test['name']
            addr = test['address']
            cmd = test['command']
            
            print(f"Testing {addr} - {name}... ", end='', flush=True)
            
            try:
                # Connect
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.connect((host, int(port)))
                
                # Send command
                response = send_command(sock, cmd)
                
                # Close
                sock.close()
                
                # Parse response
                if response and response.startswith('1;'):
                    print(f"✓ {response}")
                    success += 1
                    results[cat].append({
                        'name': name,
                        'address': addr,
                        'status': 'success',
                        'response': response
                    })
                elif response.startswith('03;'):
                    print(f"✗ ERROR: {response}")
                    errors += 1
                    results[cat].append({
                        'name': name,
                        'address': addr,
                        'status': 'error',
                        'response': response
                    })
                else:
                    print(f"? UNKNOWN: {response}")
                    errors += 1
                    results[cat].append({
                        'name': name,
                        'address': addr,
                        'status': 'unknown',
                        'response': response
                    })
                
            except Exception as e:
                print(f"✗ EXCEPTION: {e}")
                errors += 1
                results[cat].append({
                    'name': name,
                    'address': addr,
                    'status': 'exception',
                    'error': str(e)
                })
            
            time.sleep(0.5)  # Rate limiting
    
    # Summary
    print(f"\\n{'='*60}")
    print("SUMMARY")
    print(f"{'='*60}")
    print(f"Total tests: {total}")
    print(f"Success: {success}")
    print(f"Errors: {errors}")
    print(f"Success rate: {success/total*100:.1f}%")
    
    # Save results
    with open('test_results.json', 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print(f"\\nResults saved to test_results.json")


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("Usage: python3 test_addresses.py <host> <port> [category]")
        print(f"\\nAvailable categories:")
        for cat in TEST_DATA.keys():
            print(f"  - {cat}")
        sys.exit(1)
    
    host = sys.argv[1]
    port = sys.argv[2]
    category = sys.argv[3] if len(sys.argv) > 3 else None
    
    test_category(host, port, category)
''')
    
    print("✓ Created test_addresses.py")
    
    # ========================================
    # SUMMARY
    # ========================================
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)
    print(f"Total categories: {len([c for c in sorted_cats if c in categories])}")
    print(f"Total addresses: {len(grouped)}")
    print(f"Total parameters: {sum(len(addrs) for addrs in categories.values())}")
    print("\nFiles created:")
    print("  1. VIESSMANN_ADDRESSES.md - Human-readable documentation")
    print("  2. poll_list_complete.py - Complete poll list with all entries")
    print("  3. test_addresses.py - Test script to verify addresses")
    print("\nUsage:")
    print("  - Read documentation: cat VIESSMANN_ADDRESSES.md")
    print("  - Use complete poll list: cp poll_list_complete.py poll_list.py")
    print("  - Test addresses: python3 test_addresses.py BoekArc 65234 Temperaturen")
    print("="*60)


if __name__ == '__main__':
    main()
