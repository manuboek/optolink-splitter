# Viessmann VScotHO1_72 - Adressen-Dokumentation

Automatisch generierte Dokumentation mit optimierten Typen und Namen.

## Inhaltsverzeichnis

- [System und Identifikation](#system-und-identifikation)
- [Temperaturen](#temperaturen)
- [Heizkreis 1 (M1)](#heizkreis-1-m1)
- [Heizkreis 2 (M2)](#heizkreis-2-m2)
- [Heizkreis 3 (M3)](#heizkreis-3-m3)
- [Warmwasser](#warmwasser)
- [Solar](#solar)
- [Brenner](#brenner)
- [Pumpen und Relais](#pumpen-und-relais)
- [Bedienung und Betriebsart](#bedienung-und-betriebsart)
- [Externe Module](#externe-module)
- [Fehler und Störungen](#fehler-und-stoerungen)
- [Sonstiges](#sonstiges)

---

## System und Identifikation

### Adresse `0x00F8` (dezimal: 248)

#### 1. SystemIdent_SX

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x00F8` (248 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("system_systemident", 0x00F8, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x00F8;1;1;false
```

---

### Adresse `0x00F9` (dezimal: 249)

#### 1. GWGReglerkennung

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x00F9` (249 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `157` = Vitotronic 100 KC2B KC4B
- `159` = Vitotronic 200 KO1B KO2B
- `192` = Vitotronic 100 HC1
- `193` = Vitotronic 100 HC2
- `194` = Vitotronic 200 HO1
- `195` = Vitotronic 100 HC1
- `196` = Vitotronic 100 HC2
- `197` = Vitotronic 200 HO1
- `201` = Vitotronic 100 HC1
- `202` = Vitotronic 100 HC2
- `203` = Vitotronic 200 HO1
- `198` = Vitotronic 100 HC1
- `199` = Vitotronic 100 HC2
- `200` = Vitotronic 200 HO1

**Poll-List Eintrag:**

```python
("system_reglerkennung", 0x00F9, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x00F9;1;1;false
```

---

### Adresse `0x088E` (dezimal: 2190)

#### 1. Uhrzeit

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x088E` (2190 dezimal) |
| Länge | 8 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'vdatetime' |

**Poll-List Eintrag:**

```python
("system_time", 0x088E, 8, 'vdatetime'),
```

**Telnet-Lesebefehl:**

```bash
read;0x088E;8;'vdatetime'
```

---

### Adresse `0x0A10` (dezimal: 2576)

#### 1. Umschaltventil

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x0A10` (2576 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = undefiniert
- `1` = Richtung Heizen
- `2` = Mittelstellung
- `3` = Richtung Warmwasser

**Poll-List Eintrag:**

```python
("system_switching_valve", 0x0A10, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x0A10;1;1;false
```

---

### Adresse `0x572E` (dezimal: 22318)

#### 1. K2E_KonfiKennungAnschluss

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x572E` (22318 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 ohne
- `1` = 1 vorhanden

**Poll-List Eintrag:**

```python
("system_type_anschluss", 0x572E, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x572E;1;1;false
```

---

### Adresse `0x7650` (dezimal: 30288)

#### 1. GFA_Kennung

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7650` (30288 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("ctrl_type", 0x7650, 1, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0x7650;1;'raw'
```

---

### Adresse `0x7656` (dezimal: 30294)

⚠️ **Mehrere Werte an dieser Adresse** (max. 10 Bytes lesbar)

```bash
read;0x7656;10;'raw'
```

#### 1. KS_Karte_GWG_Kennung

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7656` (30294 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("system_type", 0x7656, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x7656;1;1;false
```

---

#### 2. KS_Karte_GWG_Rev_F

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7656` (30294 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("system_f", 0x7656, 2, 'b:1', 1),
```

**Telnet-Lesebefehl:**

```bash
read;0x7656;2;'b:1';1;false
```

---

#### 3. KS_Karte_GWG_Rev_R

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7656` (30294 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("system_r", 0x7656, 3, 'b:2', 1),
```

**Telnet-Lesebefehl:**

```bash
read;0x7656;3;'b:2';1;false
```

---

#### 4. KS_Karte_GWG_Typ

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7656` (30294 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("system_typ", 0x7656, 4, 'b:3', 1),
```

**Telnet-Lesebefehl:**

```bash
read;0x7656;4;'b:3';1;false
```

---

#### 5. KS_Karte_GWG_Typ1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7656` (30294 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `32` = Wandgert
- `0` = Unbekanntes Gert
- `35` = Wandgert GWG 2010
- `36` = Wandgert GWG 2012

**Poll-List Eintrag:**

```python
("system_typ1", 0x7656, 5, 'b:4', 1),
```

**Telnet-Lesebefehl:**

```bash
read;0x7656;5;'b:4';1;false
```

---

### Adresse `0x772D` (dezimal: 30509)

#### 1. K2D_KonfiKennungSTRS1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x772D` (30509 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("system_type_strs1_active", 0x772D, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x772D;1;'bool'
```

---

### Adresse `0x7795` (dezimal: 30613)

#### 1. K95_KennungDekatelM

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7795` (30613 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 ohne Vitocom 100
- `1` = 1 mit Vitocom 100

**Poll-List Eintrag:**

```python
("system_type_dekatelm", 0x7795, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x7795;1;1;false
```

---

## Temperaturen

### Adresse `0x080C` (dezimal: 2060)

#### 1. Temperatur_Hydraulische_Weiche [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x080C` (2060 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("temp_hydraulic_separator", 0x080C, 2, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x080C;2;0.1;true
```

---

### Adresse `0x0810` (dezimal: 2064)

#### 1. TiefpassTemperaturwert_KTS [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x0810` (2064 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("boiler_temp_wert", 0x0810, 2, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x0810;2;0.1;true
```

---

### Adresse `0x0812` (dezimal: 2066)

#### 1. TiefpassTemperaturwertWW1 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x0812` (2066 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("hw_temp_wert1", 0x0812, 2, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x0812;2;0.1;true
```

---

### Adresse `0x0814` (dezimal: 2068)

#### 1. TiefpassTemperaturwerWW2 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x0814` (2068 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("hw_temp_wer2", 0x0814, 2, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x0814;2;0.1;true
```

---

### Adresse `0x0816` (dezimal: 2070)

#### 1. TiefpassTemperaturwert_AGTS [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x0816` (2070 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("exhaust_temp_wert", 0x0816, 2, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x0816;2;0.1;true
```

---

### Adresse `0x081A` (dezimal: 2074)

#### 1. TiefpassTemperaturwert_VTS [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x081A` (2074 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("flow_temp_wert", 0x081A, 2, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x081A;2;0.1;true
```

---

### Adresse `0x083A` (dezimal: 2106)

#### 1. TemperaturFehler_ATS_GWG

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x083A` (2106 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = OK
- `1` = Kurzschluss
- `2` = Unterbrechung
- `3` = Referenzfehler
- `4` = Referenzfehler
- `5`
- `6` = Nicht vorhanden

**Poll-List Eintrag:**

```python
("system_temp_error_ats", 0x083A, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x083A;1;1;false
```

---

### Adresse `0x083B` (dezimal: 2107)

#### 1. TemperaturFehler_KTS_GWG

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x083B` (2107 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `6` = Nicht vorhanden
- `5`
- `4` = Referenzfehler
- `3` = Referenzfehler
- `2` = Unterbrechung
- `0` = OK
- `1` = Kurzschluss

**Poll-List Eintrag:**

```python
("system_temp_error_kts", 0x083B, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x083B;1;1;false
```

---

### Adresse `0x083C` (dezimal: 2108)

#### 1. TemperaturFehler_STS1_GWG

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x083C` (2108 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `1` = Kurzschluss
- `0` = OK
- `2` = Unterbrechung
- `3` = Referenzfehler
- `4` = Referenzfehler
- `5`
- `6` = Nicht vorhanden

**Poll-List Eintrag:**

```python
("system_temp_error_sts1", 0x083C, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x083C;1;1;false
```

---

### Adresse `0x083D` (dezimal: 2109)

#### 1. TemperaturFehler_STS2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x083D` (2109 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = OK
- `1` = Kurzschluss
- `2` = Unterbrechung
- `3` = Referenzfehler
- `4` = Referenzfehler
- `5` = Referenzfehler
- `6` = nicht vorhanden

**Poll-List Eintrag:**

```python
("storage_temp_error", 0x083D, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x083D;1;1;false
```

---

### Adresse `0x083E` (dezimal: 2110)

#### 1. TemperaturFehler_AGTS

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x083E` (2110 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = OK
- `1` = Kurzschluss
- `2` = Unterbrechung
- `3` = Referenzfehler
- `4` = Referenzfehler
- `5` = Referenzfehler
- `6` = nicht vorhanden

**Poll-List Eintrag:**

```python
("exhaust_temp_error", 0x083E, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x083E;1;1;false
```

---

### Adresse `0x0840` (dezimal: 2112)

#### 1. TemperaturFehler_VLTS_GWG

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x0840` (2112 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `6` = Nicht vorhanden
- `5`
- `4` = Referenzfehler
- `3` = Referenzfehler
- `2` = Unterbrechung
- `0` = OK
- `1` = Kurzschluss

**Poll-List Eintrag:**

```python
("system_temp_error_vlts", 0x0840, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x0840;1;1;false
```

---

### Adresse `0x088A` (dezimal: 2186)

⚠️ **Mehrere Werte an dieser Adresse** (max. 4 Bytes lesbar)

```bash
read;0x088A;4;'raw'
```

#### 1. BrennerstartsGWGReset

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x088A` (2186 dezimal) |
| Länge | 4 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("system_burner_starts", 0x088A, 4, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x088A;4;1;false
```

---

#### 2. BrennerstartsGWG

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x088A` (2186 dezimal) |
| Länge | 4 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("system_burner_starts", 0x088A, 8, 'b:4:7', 1),
```

**Telnet-Lesebefehl:**

```bash
read;0x088A;8;'b:4:7';1;false
```

---

### Adresse `0x0896` (dezimal: 2198)

#### 1. TiefpassTemperatur_RTS_A1M1 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x0896` (2198 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c1_temp_rts", 0x0896, 2, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x0896;2;0.1;true
```

---

### Adresse `0x0898` (dezimal: 2200)

#### 1. TiefpassTemperaturwert_RTS_M2 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x0898` (2200 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c2_temp_wert_rts", 0x0898, 2, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x0898;2;0.1;true
```

---

### Adresse `0x089A` (dezimal: 2202)

#### 1. TiefpassTemperaturwert_RTS_M3 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x089A` (2202 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c3_temp_wert_rts", 0x089A, 2, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x089A;2;0.1;true
```

---

### Adresse `0x089C` (dezimal: 2204)

#### 1. HO2B_SensorStatus_RTS_M1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x089C` (2204 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `1` = Kurzschluss
- `0` = OK
- `2` = Unterbrechung
- `3` = Referenzfehler
- `4` = Referenzfehler
- `5`
- `6` = Nicht vorhanden

**Poll-List Eintrag:**

```python
("c1_ho2b_sensorstatus_rts", 0x089C, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x089C;1;1;false
```

---

### Adresse `0x089D` (dezimal: 2205)

#### 1. HO2B_SensorStatus_RTS_M2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x089D` (2205 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `6` = Nicht vorhanden
- `5`
- `4` = Referenzfehler
- `3` = Referenzfehler
- `2` = Unterbrechung
- `0` = OK
- `1` = Kurzschluss

**Poll-List Eintrag:**

```python
("c2_ho2b_sensorstatus_rts", 0x089D, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x089D;1;1;false
```

---

### Adresse `0x089E` (dezimal: 2206)

#### 1. HO2B_SensorStatus_RTS_M3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x089E` (2206 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `1` = Kurzschluss
- `0` = OK
- `2` = Unterbrechung
- `3` = Referenzfehler
- `4` = Referenzfehler
- `5`
- `6` = Nicht vorhanden

**Poll-List Eintrag:**

```python
("c3_ho2b_sensorstatus_rts", 0x089E, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x089E;1;1;false
```

---

### Adresse `0x2306` (dezimal: 8966)

#### 1. BedienRTSolltemperaturA1M1 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x2306` (8966 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c1_room_setpoint", 0x2306, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x2306;1;1;false
```

---

### Adresse `0x2307` (dezimal: 8967)

#### 1. BedienRTSolltemperaturReduziertA1M1 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x2307` (8967 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c1_room_setpoint_reduced", 0x2307, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x2307;1;1;false
```

---

### Adresse `0x2308` (dezimal: 8968)

#### 1. BedienRTSoll_PartyA1M1 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x2308` (8968 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c1_room_setpoint_party", 0x2308, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x2308;1;1;false
```

---

### Adresse `0x2321` (dezimal: 8993)

#### 1. ExternRTSolltemperaturA1M1 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x2321` (8993 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c1_room_setpoint", 0x2321, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x2321;1;1;false
```

---

### Adresse `0x2544` (dezimal: 9540)

#### 1. VT_SolltemperaturA1M1 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x2544` (9540 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c1_setpoint", 0x2544, 2, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x2544;2;0.1;true
```

---

### Adresse `0x27A4` (dezimal: 10148)

#### 1. KA4_KonfiKeineFrostschutzfunktionA1M1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27A4` (10148 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = inaktiv
- `1` = aktiv

**Poll-List Eintrag:**

```python
("c1_keinefrostschutzfunktion_active", 0x27A4, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x27A4;1;'bool'
```

---

### Adresse `0x27E1` (dezimal: 10209)

#### 1. KE1_KonfiOffsetRT_SolltemperaturA1M1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27E1` (10209 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 Bereich 3 bis 23 ¡C
- `1` = 1 Bereich 10 bis 30 ¡C
- `2` = 2 Bereich 17 bis 37 ¡C

**Poll-List Eintrag:**

```python
("c1_setpoint", 0x27E1, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x27E1;1;1;false
```

---

### Adresse `0x27F1` (dezimal: 10225)

#### 1. KF1_KonfiTemperaturprogrammM1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27F1` (10225 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = Passiv
- `1` = Diagramm 1
- `2` = Diagramm 2
- `3` = Diagramm 3
- `4` = Diagramm 4
- `5` = Diagramm 5
- `6` = Default
- `7` = Default
- `8` = Default
- `9` = Default
- `10` = Default
- `11` = Default
- `12` = Default
- `13` = Default
- `14` = Default
- `15` = Default

**Poll-List Eintrag:**

```python
("c1_temp_program", 0x27F1, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x27F1;1;1;false
```

---

### Adresse `0x27FA` (dezimal: 10234)

#### 1. KFA_KonfiUeberhoehungVTSollA1 [Prozent]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27FA` (10234 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Prozent |

**Poll-List Eintrag:**

```python
("c1_ueberhoehungvtsoll", 0x27FA, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x27FA;1;1;false
```

---

### Adresse `0x27FB` (dezimal: 10235)

#### 1. KFB_KonfiDauerUeberhoehungVTSollA1_GWG2010 [Minuten]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27FB` (10235 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 2 |
| Einheit | Minuten |

**Poll-List Eintrag:**

```python
("c1_dauerueberhoehungvtsoll", 0x27FB, 1, 2, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x27FB;1;2;false
```

---

### Adresse `0x2900` (dezimal: 10496)

#### 1. VorlauftemperaturM1 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x2900` (10496 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c1_flow_temp", 0x2900, 2, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x2900;2;0.1;true
```

---

### Adresse `0x2904` (dezimal: 10500)

#### 1. VorlauftemperaturstatusA1M1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x2904` (10500 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = OK
- `1` = Kurzschluss
- `2` = nicht vorhanden
- `3` = Referenzfehler
- `4` = Referenzfehler
- `5` = Referenzfehler
- `6` = nicht vorhanden

**Poll-List Eintrag:**

```python
("c1_flow_temp", 0x2904, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x2904;1;1;false
```

---

### Adresse `0x3306` (dezimal: 13062)

#### 1. BedienRTSolltemperaturM2 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x3306` (13062 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c2_room_setpoint", 0x3306, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x3306;1;1;false
```

---

### Adresse `0x3307` (dezimal: 13063)

#### 1. BedienRTSolltemperaturReduziertM2 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x3307` (13063 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c2_room_setpoint_reduced", 0x3307, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x3307;1;1;false
```

---

### Adresse `0x3308` (dezimal: 13064)

#### 1. BedienRTSoll_PartyM2 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x3308` (13064 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c2_room_setpoint_party", 0x3308, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x3308;1;1;false
```

---

### Adresse `0x3321` (dezimal: 13089)

#### 1. ExternRTSolltemperaturM2 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x3321` (13089 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c2_room_setpoint", 0x3321, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x3321;1;1;false
```

---

### Adresse `0x3544` (dezimal: 13636)

#### 1. VT_SolltemperaturM2 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x3544` (13636 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c2_setpoint", 0x3544, 2, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x3544;2;0.1;true
```

---

### Adresse `0x37A4` (dezimal: 14244)

#### 1. KA4_KonfiKeineFrostschutzfunktionM2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37A4` (14244 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = inaktiv
- `1` = aktiv

**Poll-List Eintrag:**

```python
("c2_keinefrostschutzfunktion_active", 0x37A4, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x37A4;1;'bool'
```

---

### Adresse `0x37E1` (dezimal: 14305)

#### 1. KE1_KonfiOffsetRT_SolltemperaturM2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37E1` (14305 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 Bereich 3 bis 23 ¡C
- `1` = 1 Bereich 10 bis 30 ¡C
- `2` = 2 Bereich 17 bis 37 ¡C

**Poll-List Eintrag:**

```python
("c2_setpoint", 0x37E1, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x37E1;1;1;false
```

---

### Adresse `0x37F1` (dezimal: 14321)

#### 1. KF1_KonfiTemperaturprogrammM2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37F1` (14321 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = Passiv
- `1` = Diagramm 1
- `2` = Diagramm 2
- `3` = Diagramm 3
- `4` = Diagramm 4
- `5` = Diagramm 5
- `6` = Default
- `7` = Default
- `8` = Default
- `9` = Default
- `10` = Default
- `11` = Default
- `12` = Default
- `13` = Default
- `14` = Default
- `15` = Default

**Poll-List Eintrag:**

```python
("c2_temp_program", 0x37F1, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x37F1;1;1;false
```

---

### Adresse `0x37FA` (dezimal: 14330)

#### 1. KFA_KonfiUeberhoehungVTSollM2 [Prozent]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37FA` (14330 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Prozent |

**Poll-List Eintrag:**

```python
("c2_ueberhoehungvtsoll", 0x37FA, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x37FA;1;1;false
```

---

### Adresse `0x37FB` (dezimal: 14331)

#### 1. KFB_KonfiDauerUeberhoehungVTSollM2_GWG2010 [Minuten]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37FB` (14331 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 2 |
| Einheit | Minuten |

**Poll-List Eintrag:**

```python
("c2_dauerueberhoehungvtsoll", 0x37FB, 1, 2, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x37FB;1;2;false
```

---

### Adresse `0x3900` (dezimal: 14592)

#### 1. VorlauftemperaturM2 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x3900` (14592 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c2_flow_temp", 0x3900, 2, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x3900;2;0.1;true
```

---

### Adresse `0x4306` (dezimal: 17158)

#### 1. BedienRTSolltemperaturM3 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x4306` (17158 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c3_room_setpoint", 0x4306, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x4306;1;1;false
```

---

### Adresse `0x4307` (dezimal: 17159)

#### 1. BedienRTSolltemperaturReduziertM3 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x4307` (17159 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c3_room_setpoint_reduced", 0x4307, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x4307;1;1;false
```

---

### Adresse `0x4308` (dezimal: 17160)

#### 1. BedienRTSoll_PartyM3 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x4308` (17160 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c3_room_setpoint_party", 0x4308, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x4308;1;1;false
```

---

### Adresse `0x4321` (dezimal: 17185)

#### 1. ExternRTSolltemperaturM3 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x4321` (17185 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c3_room_setpoint", 0x4321, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x4321;1;1;false
```

---

### Adresse `0x4544` (dezimal: 17732)

#### 1. VT_SolltemperaturM3 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x4544` (17732 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c3_setpoint", 0x4544, 2, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x4544;2;0.1;true
```

---

### Adresse `0x47A4` (dezimal: 18340)

#### 1. KA4_KonfiKeineFrostschutzfunktionM3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47A4` (18340 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = inaktiv
- `1` = aktiv

**Poll-List Eintrag:**

```python
("c3_keinefrostschutzfunktion_active", 0x47A4, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x47A4;1;'bool'
```

---

### Adresse `0x47E1` (dezimal: 18401)

#### 1. KE1_KonfiOffsetRT_SolltemperaturM3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47E1` (18401 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 Bereich 3 bis 23 ¡C
- `1` = 1 Bereich 10 bis 30 ¡C
- `2` = 2 Bereich 17 bis 37 ¡C

**Poll-List Eintrag:**

```python
("c3_setpoint", 0x47E1, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x47E1;1;1;false
```

---

### Adresse `0x47F1` (dezimal: 18417)

#### 1. KF1_KonfiTemperaturprogrammM3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47F1` (18417 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = Passiv
- `1` = Diagramm 1
- `2` = Diagramm 2
- `3` = Diagramm 3
- `4` = Diagramm 4
- `5` = Diagramm 5
- `6` = Default
- `7` = Default
- `8` = Default
- `9` = Default
- `10` = Default
- `11` = Default
- `12` = Default
- `13` = Default
- `14` = Default
- `15` = Default

**Poll-List Eintrag:**

```python
("c3_temp_program", 0x47F1, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x47F1;1;1;false
```

---

### Adresse `0x47FA` (dezimal: 18426)

#### 1. KFA_KonfiUeberhoehungVTSollM3 [Prozent]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47FA` (18426 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Prozent |

**Poll-List Eintrag:**

```python
("c3_ueberhoehungvtsoll", 0x47FA, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x47FA;1;1;false
```

---

### Adresse `0x47FB` (dezimal: 18427)

#### 1. KFB_KonfiDauerUeberhoehungVTSollM3_GWG2010 [Minuten]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47FB` (18427 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 2 |
| Einheit | Minuten |

**Poll-List Eintrag:**

```python
("c3_dauerueberhoehungvtsoll", 0x47FB, 1, 2, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x47FB;1;2;false
```

---

### Adresse `0x4900` (dezimal: 18688)

#### 1. VorlauftemperaturM3 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x4900` (18688 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c3_flow_temp", 0x4900, 2, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x4900;2;0.1;true
```

---

### Adresse `0x5525` (dezimal: 21797)

#### 1. TiefpassTemperaturwert_ATS [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x5525` (21797 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("outside_temp_wert", 0x5525, 2, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x5525;2;0.1;true
```

---

### Adresse `0x6300` (dezimal: 25344)

#### 1. Bedien_WW_Solltemperatur [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x6300` (25344 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("hw_setpoint", 0x6300, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x6300;1;1;false
```

---

### Adresse `0x6500` (dezimal: 25856)

#### 1. WW_SolltemperaturAktuell [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x6500` (25856 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("hw_setpoint_actual", 0x6500, 2, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x6500;2;0.1;true
```

---

### Adresse `0x6564` (dezimal: 25956)

#### 1. Solarkollektortemperatur [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x6564` (25956 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("solar_collector_temp", 0x6564, 2, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x6564;2;0.1;true
```

---

### Adresse `0x6566` (dezimal: 25958)

#### 1. SolarSpeichertemperatur [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x6566` (25958 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("solar_storage_temp", 0x6566, 2, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x6566;2;0.1;true
```

---

### Adresse `0x6756` (dezimal: 26454)

#### 1. K56_KonfiWW_SolltempBereichGWG

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x6756` (26454 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 Bereich 10-60¡C
- `1` = 1Bereich 10-Maximum

**Poll-List Eintrag:**

```python
("hw_setpoint_temp_range", 0x6756, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x6756;1;1;false
```

---

### Adresse `0x6758` (dezimal: 26456)

#### 1. K58_KonfiWW_Solltemperatur2 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x6758` (26456 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("hw_setpoint", 0x6758, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x6758;1;1;false
```

---

### Adresse `0x7790` (dezimal: 30608)

#### 1. K90_KonfiZeitkonstAussentemperatur [Minuten]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7790` (30608 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Minuten |

**Poll-List Eintrag:**

```python
("time_konstaussentemperatur", 0x7790, 1, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x7790;1;0.1;true
```

---

### Adresse `0x7797` (dezimal: 30615)

#### 1. K97_Konfi_Aussentemperatur

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7797` (30615 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = vom Sensor
- `1` = vom LON uebernehmen
- `2` = auf LON senden

**Poll-List Eintrag:**

```python
("outside_temp", 0x7797, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x7797;1;1;false
```

---

### Adresse `0x779B` (dezimal: 30619)

#### 1. K9B_KonfiVT_SolltemperaturExternV100_V333 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x779B` (30619 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("setpoint", 0x779B, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x779B;1;1;false
```

---

### Adresse `0xA14F` (dezimal: 41295)

#### 1. nvoOATemp

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA14F` (41295 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.01 |

**Poll-List Eintrag:**

```python
("nvooatemp", 0xA14F, 2, 0.01, True),
```

**Telnet-Lesebefehl:**

```bash
read;0xA14F;2;0.01;true
```

---

### Adresse `0xA393` (dezimal: 41875)

#### 1. nvoSupplyTemp_CFDM [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA393` (41875 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.01 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("nvosupplytemp_cfdm", 0xA393, 2, 0.01, True),
```

**Telnet-Lesebefehl:**

```bash
read;0xA393;2;0.01;true
```

---

### Adresse `0xA3C3` (dezimal: 41923)

#### 1. nvoDHWC_ActTemp [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA3C3` (41923 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.01 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("nvodhwc_acttemp", 0xA3C3, 2, 0.01, True),
```

**Telnet-Lesebefehl:**

```bash
read;0xA3C3;2;0.01;true
```

---

### Adresse `0xCF08` (dezimal: 53000)

#### 1. SM1_K08_Speichermaximaltemperatur [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF08` (53000 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("storage_k08_storage_max_imaltemperatur", 0xCF08, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF08;1;1;false
```

---

### Adresse `0xCF09` (dezimal: 53001)

#### 1. SM1_K09_Kollektormaximaltemperatur [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF09` (53001 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("solar_k09_collector_max_imaltemperatur", 0xCF09, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF09;1;1;false
```

---

### Adresse `0xCF0B` (dezimal: 53003)

#### 1. SM1_K0B_Kollektorfrostschutzfunktion

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF0B` (53003 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'raw' |

**Mögliche Werte:**

- `1`

**Poll-List Eintrag:**

```python
("solar_k0b_collector_frost_protection_funktion", 0xCF0B, 1, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF0B;1;'raw'
```

---

### Adresse `0xCF10` (dezimal: 53008)

#### 1. SM1_K10_Zieltemperaturregelung

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF10` (53008 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'raw' |

**Mögliche Werte:**

- `1`

**Poll-List Eintrag:**

```python
("storage_k10_zieltemperaturregelung", 0xCF10, 1, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF10;1;'raw'
```

---

### Adresse `0xCF11` (dezimal: 53009)

#### 1. SM1_K11_Speichersolltemperatur [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF11` (53009 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("storage_setpoint", 0xCF11, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF11;1;1;false
```

---

### Adresse `0xCF12` (dezimal: 53010)

#### 1. SM1_K12_Kollektorminimaltemperatur [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF12` (53010 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("solar_k12_collector_min_imaltemperatur", 0xCF12, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF12;1;1;false
```

---

### Adresse `0xCF24` (dezimal: 53028)

#### 1. SM1_K24_Einschalttemp_Thermostat [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF24` (53028 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("solar_k24_on_schalttemp_thermostat", 0xCF24, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF24;1;1;false
```

---

### Adresse `0xCF25` (dezimal: 53029)

#### 1. SM1_K25_Ausschalttemp_Thermostat [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF25` (53029 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("solar_k25_off_schalttemp_thermostat", 0xCF25, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF25;1;1;false
```

---

## Heizkreis 1 (M1)

### Adresse `0x2302` (dezimal: 8962)

#### 1. BedienSparbetriebA1M1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x2302` (8962 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("c1_economy_active", 0x2302, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x2302;1;'bool'
```

---

### Adresse `0x2303` (dezimal: 8963)

#### 1. BedienPartybetriebA1M1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x2303` (8963 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("c1_party_active", 0x2303, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x2303;1;'bool'
```

---

### Adresse `0x2309` (dezimal: 8969)

#### 1. FerienBeginnA1M1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x2309` (8969 dezimal) |
| Länge | 8 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'vdatetime' |

**Poll-List Eintrag:**

```python
("c1_vacation_start", 0x2309, 8, 'vdatetime'),
```

**Telnet-Lesebefehl:**

```bash
read;0x2309;8;'vdatetime'
```

---

### Adresse `0x2311` (dezimal: 8977)

#### 1. FerienEndeA1M1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x2311` (8977 dezimal) |
| Länge | 8 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'vdatetime' |

**Poll-List Eintrag:**

```python
("c1_vacation_end", 0x2311, 8, 'vdatetime'),
```

**Telnet-Lesebefehl:**

```bash
read;0x2311;8;'vdatetime'
```

---

### Adresse `0x2323` (dezimal: 8995)

#### 1. BedienteilBA_GWGA1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x2323` (8995 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = Abschalt
- `1` = Nur WW
- `2` = Heizen + WW
- `3` = Dauernd Reduziert
- `4` = Dauernd Normal

**Poll-List Eintrag:**

```python
("c1_mode", 0x2323, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x2323;1;1;false
```

---

### Adresse `0x2330` (dezimal: 9008)

#### 1. NRx_PartybetriebA1M1_D

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x2330` (9008 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("c1_party_active", 0x2330, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x2330;1;'bool'
```

---

### Adresse `0x2331` (dezimal: 9009)

#### 1. NRx_SparbetriebA1M1_D

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x2331` (9009 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("c1_economy_active", 0x2331, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x2331;1;'bool'
```

---

### Adresse `0x2500` (dezimal: 9472)

⚠️ **Mehrere Werte an dieser Adresse** (max. 32 Bytes lesbar)

```bash
read;0x2500;32;'raw'
```

#### 1. HK_AktuelleBetriebsartA1M1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x2500` (9472 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = Abschaltbetrieb
- `1` = Reduzierter Betrieb
- `2` = Normalbetrieb
- `3` = Normalbetrieb

**Poll-List Eintrag:**

```python
("c1_mode_actual", 0x2500, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x2500;1;1;false
```

---

#### 2. HK_Frostgefahr_aktivA1M1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x2500` (9472 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = inaktiv
- `1` = aktiv

**Poll-List Eintrag:**

```python
("c1_frost_gefahr_active", 0x2500, 2, 'b:1', 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x2500;2;'b:1';'bool'
```

---

#### 3. HK_RaumsolltemperaturaktuellA1M1 [Grad C]

ℹ️ **Hinweis:** Diese Adresse enthält mehrere Werte. Die Raumsolltemperatur befindet sich an Bytes 12-13 (0-basiert).

**Empfohlener Poll-List Eintrag mit ByteBit-Filter:**

```python
("c1_temp_room_setpoint_actual", 0x2500, 14, 'b:12:13', 0.1, True),
```

**Beispiel:** Raw-Daten `...01b400...` an Bytes 12-13 → 0xB400 = 180 (little endian) → 180 × 0.1 = 18.0°C

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x2500` (9472 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Telnet-Lesebefehl:**

```bash
read;0x2500;14;'b:12:13';0.1;true
```

---

### Adresse `0x2520` (dezimal: 9504)

#### 1. HK1_Kennung

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x2520` (9504 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0`
- `1`
- `2`

**Poll-List Eintrag:**

```python
("hk1_type", 0x2520, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x2520;1;1;false
```

---

### Adresse `0x2521` (dezimal: 9505)

#### 1. HK_ReglervarianteA1M1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x2521` (9505 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = Konstantregelung
- `1` = VT-Soll-Vorgabe ueber LON
- `2` = Witterungsgefuehrte Regelung
- `3` = Raumregelung
- `4` = Estrichprogramm aktiv
- `5` = Heizkreis nicht vorhanden

**Poll-List Eintrag:**

```python
("c1_reglervariante", 0x2521, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x2521;1;1;false
```

---

### Adresse `0x2535` (dezimal: 9525)

#### 1. HK_FerienbetriebA1M1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x2535` (9525 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = inaktiv
- `1` = aktiv

**Poll-List Eintrag:**

```python
("c1_vacation_mode_active", 0x2535, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x2535;1;'bool'
```

---

### Adresse `0x2549` (dezimal: 9545)

#### 1. ExtBetriebsartenumschaltung_A1M1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x2549` (9545 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("c1_extbetriebsartenumschaltung_active", 0x2549, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x2549;1;'bool'
```

---

### Adresse `0x27A0` (dezimal: 10144)

#### 1. KA0_KonfiKennungFBA1M1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27A0` (10144 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `4`
- `0`
- `1`
- `2`
- `3`

**Poll-List Eintrag:**

```python
("c1_type_remote_control", 0x27A0, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x27A0;1;1;false
```

---

### Adresse `0x27A1` (dezimal: 10145)

#### 1. KA1_GWG_Sperren_FB_HK1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27A1` (10145 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("hk1_active", 0x27A1, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x27A1;1;'bool'
```

---

### Adresse `0x27A2` (dezimal: 10146)

#### 1. KA2_KonfiSpeichervorrangA1M1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27A2` (10146 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 kein Speichervorrang
- `1` = 1 Vorrang auf Mischer
- `2` = 2 Speichervorrang
- `3` = 3 gleitender Vorrang
- `4` = 4 gleitender Vorrang
- `5` = 5 gleitender Vorrang
- `6` = 6 gleitender Vorrang
- `7` = 7 gleitender Vorrang
- `8` = 8 gleitender Vorrang
- `9` = 9 gleitender Vorrang
- `10` = 10 gleitender Vorrang
- `11` = 11 gleitender Vorrang
- `12` = 12 gleitender Vorrang
- `13` = 13 gleitender Vorrang
- `14` = 14 gleitender Vorrang
- `15` = 15 gleitender Vorrang

**Poll-List Eintrag:**

```python
("c1_storage_vorrang", 0x27A2, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x27A2;1;1;false
```

---

### Adresse `0x27A3` (dezimal: 10147)

#### 1. KA3_KonfiFrostgrenzeA1M1_GWG_4 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27A3` (10147 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c1_frost_limit", 0x27A3, 1, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x27A3;1;0.1;true
```

---

### Adresse `0x27A5` (dezimal: 10149)

#### 1. KA5_KonfSommersparSchaltschwelleA1M1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27A5` (10149 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 ohne HPL-Funktion
- `1` = 1 AT > RTsoll + 5 K
- `2` = 2 AT > RTsoll + 4 K
- `3` = 3 AT > RTsoll + 3 K
- `4` = 4 AT > RTsoll + 2 K
- `5` = 5 AT > RTsoll + 1 K
- `6` = 6 AT > RTsoll
- `7` = 7 AT > RTsoll - 1 K
- `8` = 8 AT > RTsoll - 2 K
- `9` = 9 AT > RTsoll - 3 K
- `10` = 10 AT > RTsoll - 4 K
- `11` = 11 AT > RTsoll - 5 K
- `12` = 12 AT > RTsoll - 6 K
- `13` = 13 AT > RTsoll - 7 K
- `14` = 14 AT > RTsoll - 8 K
- `15` = 15 AT > RTsoll - 9 K

**Poll-List Eintrag:**

```python
("c1_summer_eco_threshold", 0x27A5, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x27A5;1;1;false
```

---

### Adresse `0x27A6` (dezimal: 10150)

#### 1. KA6_KonfiAbsolutSommersparA1M1 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27A6` (10150 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c1_summer_eco", 0x27A6, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x27A6;1;1;false
```

---

### Adresse `0x27A7` (dezimal: 10151)

#### 1. KA7_KonfiMischersparfunktionM1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27A7` (10151 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("c1_mixer_economy_funktion_active", 0x27A7, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x27A7;1;'bool'
```

---

### Adresse `0x27A9` (dezimal: 10153)

#### 1. KA9_KonfiHKpumpeBeiReduziertA1M1 [Minuten]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27A9` (10153 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Minuten |

**Poll-List Eintrag:**

```python
("c1_hkpumpebeireduziert", 0x27A9, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x27A9;1;1;false
```

---

### Adresse `0x27B0` (dezimal: 10160)

#### 1. KB0_KonfiRaumaufschaltungA1M1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27B0` (10160 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 WS - WS
- `1` = 1 WS - RS
- `2` = 2 RS - WS
- `3` = 3 RS - RS

**Poll-List Eintrag:**

```python
("c1_room_aufschaltung", 0x27B0, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x27B0;1;1;false
```

---

### Adresse `0x27B2` (dezimal: 10162)

#### 1. KB2_KonfiRaumeinflussA1M1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27B2` (10162 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("c1_room_on_fluss", 0x27B2, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x27B2;1;1;false
```

---

### Adresse `0x27B5` (dezimal: 10165)

#### 1. KB5_KonfiRaumSommerspar_GWGA1M1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27B5` (10165 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("c1_summer_eco", 0x27B5, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x27B5;1;1;false
```

---

### Adresse `0x27C5` (dezimal: 10181)

#### 1. KC5_KonfiMinimalbegrenzungA1M1 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27C5` (10181 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c1_min_imalbegrenzung", 0x27C5, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x27C5;1;1;false
```

---

### Adresse `0x27C6` (dezimal: 10182)

#### 1. KC6_KonfiMaxbegrenzung_VT_SollwertA1M1 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27C6` (10182 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c1_max_begrenzung_setpoint", 0x27C6, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x27C6;1;1;false
```

---

### Adresse `0x27D3` (dezimal: 10195)

#### 1. KD3_KonfiNeigungA1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27D3` (10195 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Float (signed) |
| Skalierung | 0.1 |

**Poll-List Eintrag:**

```python
("c1_slope", 0x27D3, 1, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x27D3;1;0.1;true
```

---

### Adresse `0x27D4` (dezimal: 10196)

#### 1. KD4_KonfiNiveauA1 [K]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27D4` (10196 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | K |

**Poll-List Eintrag:**

```python
("c1_level", 0x27D4, 1, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x27D4;1;0.1;true
```

---

### Adresse `0x27D5` (dezimal: 10197)

#### 1. KD5_WirkungExtBA_UmschaltungA1M1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27D5` (10197 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 Abschalt-Reduziert
- `1` = 1 Heizbetrieb

**Poll-List Eintrag:**

```python
("c1_switching_ung", 0x27D5, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x27D5;1;1;false
```

---

### Adresse `0x27D6` (dezimal: 10198)

#### 1. KD6_GWG_HKP1_Funktion_ExtSperren

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27D6` (10198 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = Pumpe in Regelbetrieb
- `1` = Pumpe zwangsweise ausschalten
- `2` = Pumpe zwangsweise einschalten

**Poll-List Eintrag:**

```python
("extsperren", 0x27D6, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x27D6;1;1;false
```

---

### Adresse `27D7` (dezimal: 10199)

#### 1. KD7_GWG_HKP1_Funktion_ExtAnforderung

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `27D7` (10199 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = Pumpe in Regelbetrieb
- `1` = Pumpe zwangsweise ausschalten
- `2` = Pumpe zwangsweise einschalten

**Poll-List Eintrag:**

```python
("extanforderung", 27D7, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;27D7;1;1;false
```

---

### Adresse `0x27D8` (dezimal: 10200)

#### 1. KD8_GWG_HK1_Zuordnung_BA_auf_DigEingang

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27D8` (10200 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `3` = BA-Umschaltung über EA1 Eingang 3
- `0` = Keine Betriebsartenumschaltung
- `1` = BA-Umschaltung über EA1 / ext AE Eingang 1
- `2` = BA-Umschaltung über EA1 / ext AE Eingang 2

**Poll-List Eintrag:**

```python
("digeingang", 0x27D8, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x27D8;1;1;false
```

---

### Adresse `0x27E2` (dezimal: 10210)

#### 1. KE2_KonfiRT_KorrekturFernbedienungA1M1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27E2` (10210 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("c1_korrekturfernbedienung", 0x27E2, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x27E2;1;1;false
```

---

### Adresse `0x27E5` (dezimal: 10213)

#### 1. KE5_KonfiKennung_D_PumpeA1_GWG

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27E5` (10213 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 stufig
- `1` = 1 drehzahlgeregelt

**Poll-List Eintrag:**

```python
("c1_type_pump", 0x27E5, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x27E5;1;1;false
```

---

### Adresse `0x27E6` (dezimal: 10214)

#### 1. KE6_KonfiMaxDrehzahlA1M1_GWG [Prozent]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27E6` (10214 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Prozent |

**Poll-List Eintrag:**

```python
("c1_max_speed", 0x27E6, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x27E6;1;1;false
```

---

### Adresse `0x27E7` (dezimal: 10215)

#### 1. KE7_KonfiMinDrehzahlA1M1_GWG [Prozent]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27E7` (10215 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Prozent |

**Poll-List Eintrag:**

```python
("c1_min_speed", 0x27E7, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x27E7;1;1;false
```

---

### Adresse `0x27E8` (dezimal: 10216)

#### 1. KE8_KonfiNebenbetriebA1M1_GWG

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27E8` (10216 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 minimal nach Cod. E7
- `1` = 1 reduziert nach Cod. E9

**Poll-List Eintrag:**

```python
("c1_nebenbetrieb", 0x27E8, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x27E8;1;1;false
```

---

### Adresse `0x27E9` (dezimal: 10217)

#### 1. KE9_KonfiDrehzahlReduziertA1M1_GWG [Prozent]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27E9` (10217 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Prozent |

**Poll-List Eintrag:**

```python
("c1_speed_reduced", 0x27E9, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x27E9;1;1;false
```

---

### Adresse `0x27F2` (dezimal: 10226)

#### 1. KF2_KonfiPartyzeitGWGA1 [Stunden]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27F2` (10226 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Stunden |

**Poll-List Eintrag:**

```python
("c1_party_time", 0x27F2, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x27F2;1;1;false
```

---

### Adresse `0x27F8` (dezimal: 10232)

#### 1. KF8_KonfiStartModTRSollredA1 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27F8` (10232 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c1_startmodtrsollred", 0x27F8, 1, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x27F8;1;0.1;true
```

---

### Adresse `0x27F9` (dezimal: 10233)

#### 1. KF9_KonfiEndeModTRSollredA1 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x27F9` (10233 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c1_end_modtrsollred", 0x27F9, 1, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x27F9;1;0.1;true
```

---

### Adresse `0x2906` (dezimal: 10502)

#### 1. HK_PumpenzustandA1M1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x2906` (10502 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("c1_pump_nzustand_active", 0x2906, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x2906;1;'bool'
```

---

## Heizkreis 2 (M2)

### Adresse `0x3302` (dezimal: 13058)

#### 1. BedienSparbetriebM2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x3302` (13058 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("c2_economy_active", 0x3302, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x3302;1;'bool'
```

---

### Adresse `0x3303` (dezimal: 13059)

#### 1. BedienPartybetriebM2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x3303` (13059 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("c2_party_active", 0x3303, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x3303;1;'bool'
```

---

### Adresse `0x3309` (dezimal: 13065)

#### 1. FerienBeginnM2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x3309` (13065 dezimal) |
| Länge | 8 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'vdatetime' |

**Poll-List Eintrag:**

```python
("c2_vacation_start", 0x3309, 8, 'vdatetime'),
```

**Telnet-Lesebefehl:**

```bash
read;0x3309;8;'vdatetime'
```

---

### Adresse `0x3311` (dezimal: 13073)

#### 1. FerienEndeM2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x3311` (13073 dezimal) |
| Länge | 8 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'vdatetime' |

**Poll-List Eintrag:**

```python
("c2_vacation_end", 0x3311, 8, 'vdatetime'),
```

**Telnet-Lesebefehl:**

```bash
read;0x3311;8;'vdatetime'
```

---

### Adresse `0x3323` (dezimal: 13091)

#### 1. BedienteilBA_GWGM2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x3323` (13091 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = Abschalt
- `1` = Nur WW
- `2` = Heizen + WW
- `3` = Dauernd Reduziert
- `4` = Dauernd Normal

**Poll-List Eintrag:**

```python
("c2_mode", 0x3323, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x3323;1;1;false
```

---

### Adresse `0x3330` (dezimal: 13104)

#### 1. NRx_PartybetriebM2_D

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x3330` (13104 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("c2_party_active", 0x3330, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x3330;1;'bool'
```

---

### Adresse `0x3331` (dezimal: 13105)

#### 1. NRx_SparbetriebM2_D

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x3331` (13105 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("c2_economy_active", 0x3331, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x3331;1;'bool'
```

---

### Adresse `0x3500` (dezimal: 13568)

⚠️ **Mehrere Werte an dieser Adresse** (max. 33 Bytes lesbar)

```bash
read;0x3500;33;'raw'
```

#### 1. HK_AktuelleBetriebsartM2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x3500` (13568 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = Abschaltbetrieb
- `1` = Reduzierter Betrieb
- `2` = Normalbetrieb
- `3` = Normalbetrieb

**Poll-List Eintrag:**

```python
("c2_mode_actual", 0x3500, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x3500;1;1;false
```

---

#### 2. HK_Frostgefahr_aktivM2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x3500` (13568 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = inaktiv
- `1` = aktiv

**Poll-List Eintrag:**

```python
("c2_frost_gefahr_active", 0x3500, 2, 'b:1', 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x3500;2;'b:1';'bool'
```

---

#### 3. HK_RaumsolltemperaturaktuellM2 [Grad C]

ℹ️ **Hinweis:** Diese Adresse enthält mehrere Werte. Die Raumsolltemperatur befindet sich an Bytes 12-13 (0-basiert).

**Empfohlener Poll-List Eintrag mit ByteBit-Filter:**

```python
("c2_temp_room_setpoint_actual", 0x3500, 14, 'b:12:13', 0.1, True),
```

**Beispiel:** Raw-Daten `...01b400...` an Bytes 12-13 → 0xB400 = 180 (little endian) → 180 × 0.1 = 18.0°C

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x3500` (13568 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Telnet-Lesebefehl:**

```bash
read;0x3500;14;'b:12:13';0.1;true
```

---

### Adresse `0x3521` (dezimal: 13601)

#### 1. HK_ReglervarianteM2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x3521` (13601 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = Konstantregelung
- `1` = VT-Soll-Vorgabe ueber LON
- `2` = Witterungsgefuehrte Regelung
- `3` = Raumregelung
- `4` = Estrichprogramm aktiv
- `5` = Heizkreis nicht vorhanden

**Poll-List Eintrag:**

```python
("c2_reglervariante", 0x3521, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x3521;1;1;false
```

---

### Adresse `0x3535` (dezimal: 13621)

#### 1. HK_FerienbetriebM2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x3535` (13621 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = inaktiv
- `1` = aktiv

**Poll-List Eintrag:**

```python
("c2_vacation_mode_active", 0x3535, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x3535;1;'bool'
```

---

### Adresse `0x3549` (dezimal: 13641)

#### 1. ExtBetriebsartenumschaltung_M2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x3549` (13641 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("c2_extbetriebsartenumschaltung_active", 0x3549, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x3549;1;'bool'
```

---

### Adresse `0x37A0` (dezimal: 14240)

#### 1. KA0_KonfiKennungFBM2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37A0` (14240 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `3`
- `2`
- `1`
- `0`
- `4`

**Poll-List Eintrag:**

```python
("c2_type_remote_control", 0x37A0, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x37A0;1;1;false
```

---

### Adresse `0x37A1` (dezimal: 14241)

#### 1. KA1_GWG_Sperren_FB_HK2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37A1` (14241 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("hk2_active", 0x37A1, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x37A1;1;'bool'
```

---

### Adresse `0x37A2` (dezimal: 14242)

#### 1. KA2_KonfiSpeichervorrangM2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37A2` (14242 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 kein Speichervorrang
- `1` = 1 Vorrang auf Mischer
- `2` = 2 Speichervorrang
- `3` = 3 gleitender Vorrang
- `4` = 4 gleitender Vorrang
- `5` = 5 gleitender Vorrang
- `6` = 6 gleitender Vorrang
- `7` = 7 gleitender Vorrang
- `8` = 8 gleitender Vorrang
- `9` = 9 gleitender Vorrang
- `10` = 10 gleitender Vorrang
- `11` = 11 gleitender Vorrang
- `12` = 12 gleitender Vorrang
- `13` = 13 gleitender Vorrang
- `14` = 14 gleitender Vorrang
- `15` = 15 gleitender Vorrang

**Poll-List Eintrag:**

```python
("c2_storage_vorrang", 0x37A2, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x37A2;1;1;false
```

---

### Adresse `0x37A3` (dezimal: 14243)

#### 1. KA3_KonfiFrostgrenzeM2_GWG_4 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37A3` (14243 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c2_frost_limit", 0x37A3, 1, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x37A3;1;0.1;true
```

---

### Adresse `0x37A5` (dezimal: 14245)

#### 1. KA5_KonfSommersparSchaltschwelleM2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37A5` (14245 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 ohne HPL-Funktion
- `1` = 1 AT > RTsoll + 5 K
- `2` = 2 AT > RTsoll + 4 K
- `3` = 3 AT > RTsoll + 3 K
- `4` = 4 AT > RTsoll + 2 K
- `5` = 5 AT > RTsoll + 1 K
- `6` = 6 AT > RTsoll
- `7` = 7 AT > RTsoll - 1 K
- `8` = 8 AT > RTsoll - 2 K
- `9` = 9 AT > RTsoll - 3 K
- `10` = 10 AT > RTsoll - 4 K
- `11` = 11 AT > RTsoll - 5 K
- `12` = 12 AT > RTsoll - 6 K
- `13` = 13 AT > RTsoll - 7 K
- `14` = 14 AT > RTsoll - 8 K
- `15` = 15 AT > RTsoll - 9 K

**Poll-List Eintrag:**

```python
("c2_summer_eco_threshold", 0x37A5, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x37A5;1;1;false
```

---

### Adresse `0x37A6` (dezimal: 14246)

#### 1. KA6_KonfiAbsolutSommersparM2 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37A6` (14246 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c2_summer_eco", 0x37A6, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x37A6;1;1;false
```

---

### Adresse `0x37A7` (dezimal: 14247)

#### 1. KA7_KonfiMischersparfunktionM2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37A7` (14247 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("c2_mixer_economy_funktion_active", 0x37A7, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x37A7;1;'bool'
```

---

### Adresse `0x37A8` (dezimal: 14248)

#### 1. KA8_KonfiWirkung_aufPumpe

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37A8` (14248 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 ohne
- `1` = 1 M2 setzt Anforderung an Int.Pumpe

**Poll-List Eintrag:**

```python
("wirkung_aufpumpe", 0x37A8, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x37A8;1;1;false
```

---

### Adresse `0x37A9` (dezimal: 14249)

#### 1. KA9_KonfiHKpumpeBeiReduziertM2 [Minuten]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37A9` (14249 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Minuten |

**Poll-List Eintrag:**

```python
("c2_hkpumpebeireduziert", 0x37A9, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x37A9;1;1;false
```

---

### Adresse `0x37B0` (dezimal: 14256)

#### 1. KB0_KonfiRaumaufschaltungM2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37B0` (14256 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 WS - WS
- `1` = 1 WS - RS
- `2` = 2 RS - WS
- `3` = 3 RS - RS

**Poll-List Eintrag:**

```python
("c2_room_aufschaltung", 0x37B0, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x37B0;1;1;false
```

---

### Adresse `0x37B2` (dezimal: 14258)

#### 1. KB2_KonfiRaumeinflussM2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37B2` (14258 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("c2_room_on_fluss", 0x37B2, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x37B2;1;1;false
```

---

### Adresse `0x37B5` (dezimal: 14261)

#### 1. KB5_KonfiRaumSommerspar_GWGM2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37B5` (14261 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("c2_summer_eco", 0x37B5, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x37B5;1;1;false
```

---

### Adresse `0x37C5` (dezimal: 14277)

#### 1. KC5_KonfiMinimalbegrenzungM2 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37C5` (14277 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c2_min_imalbegrenzung", 0x37C5, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x37C5;1;1;false
```

---

### Adresse `0x37C6` (dezimal: 14278)

#### 1. KC6_KonfiMaxbegrenzung_VT_SollwertM2 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37C6` (14278 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c2_max_begrenzung_setpoint", 0x37C6, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x37C6;1;1;false
```

---

### Adresse `0x37D3` (dezimal: 14291)

#### 1. KD3_KonfiNeigungM2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37D3` (14291 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Float (signed) |
| Skalierung | 0.1 |

**Poll-List Eintrag:**

```python
("c2_slope", 0x37D3, 1, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x37D3;1;0.1;true
```

---

### Adresse `0x37D4` (dezimal: 14292)

#### 1. KD4_KonfiNiveauM2 [K]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37D4` (14292 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | K |

**Poll-List Eintrag:**

```python
("c2_level", 0x37D4, 1, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x37D4;1;0.1;true
```

---

### Adresse `0x37D5` (dezimal: 14293)

#### 1. KD5_WirkungExtBA_UmschaltungM2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37D5` (14293 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = Abschalt-Reduziert
- `1` = Heizbetrieb

**Poll-List Eintrag:**

```python
("c2_switching_ung", 0x37D5, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x37D5;1;1;false
```

---

### Adresse `0x37D6` (dezimal: 14294)

#### 1. KD6_GWG_HKP2_Funktion_ExtSperren

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37D6` (14294 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = Pumpe in Regelbetrieb
- `2` = Pumpe zwangsweise einschalten
- `1` = Pumpe zwangsweise ausschalten

**Poll-List Eintrag:**

```python
("extsperren", 0x37D6, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x37D6;1;1;false
```

---

### Adresse `37D7` (dezimal: 14295)

#### 1. KD7_GWG_HKP2_Funktion_ExtAnforderung

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `37D7` (14295 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `2` = Pumpe zwangsweise einschalten
- `1` = Pumpe zwangsweise ausschalten
- `0` = Pumpe in Regelbetrieb

**Poll-List Eintrag:**

```python
("extanforderung", 37D7, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;37D7;1;1;false
```

---

### Adresse `0x37D8` (dezimal: 14296)

#### 1. KD8_GWG_HK2_Zuordnung_BA_auf_DigEingang

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37D8` (14296 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `2` = BA-Umschaltung über EA1 / ext AE Eingang 2
- `1` = BA-Umschaltung über EA1 / ext AE Eingang 1
- `0` = Keine Betriebsartenumschaltung
- `3` = BA-Umschaltung über EA1 Eingang 3

**Poll-List Eintrag:**

```python
("digeingang", 0x37D8, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x37D8;1;1;false
```

---

### Adresse `0x37E2` (dezimal: 14306)

#### 1. KE2_KonfiRT_KorrekturFernbedienungM2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37E2` (14306 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("c2_korrekturfernbedienung", 0x37E2, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x37E2;1;1;false
```

---

### Adresse `0x37E5` (dezimal: 14309)

#### 1. KE5_KonfiKennung_D_PumpeM2_GWG

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37E5` (14309 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 stufig
- `1` = 1 drehzahlgeregelt

**Poll-List Eintrag:**

```python
("c2_type_pump", 0x37E5, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x37E5;1;1;false
```

---

### Adresse `0x37E6` (dezimal: 14310)

#### 1. KE6_KonfiMaxDrehzahlM2_GWG [Prozent]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37E6` (14310 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Prozent |

**Poll-List Eintrag:**

```python
("c2_max_speed", 0x37E6, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x37E6;1;1;false
```

---

### Adresse `0x37E7` (dezimal: 14311)

#### 1. KE7_KonfiMinDrehzahlM2_GWG [Prozent]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37E7` (14311 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Prozent |

**Poll-List Eintrag:**

```python
("c2_min_speed", 0x37E7, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x37E7;1;1;false
```

---

### Adresse `0x37E8` (dezimal: 14312)

#### 1. KE8_KonfiNebenbetriebM2_GWG

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37E8` (14312 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 minimal nach Cod. E7
- `1` = 1 reduziert nach Cod. E9

**Poll-List Eintrag:**

```python
("c2_nebenbetrieb", 0x37E8, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x37E8;1;1;false
```

---

### Adresse `0x37E9` (dezimal: 14313)

#### 1. KE9_KonfiDrehzahlReduziertM2_GWG [Prozent]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37E9` (14313 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Prozent |

**Poll-List Eintrag:**

```python
("c2_speed_reduced", 0x37E9, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x37E9;1;1;false
```

---

### Adresse `0x37F2` (dezimal: 14322)

#### 1. KF2_KonfiPartyzeitGWGM2 [Stunden]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37F2` (14322 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Stunden |

**Poll-List Eintrag:**

```python
("c2_party_time", 0x37F2, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x37F2;1;1;false
```

---

### Adresse `0x37F8` (dezimal: 14328)

#### 1. KF8_KonfiStartModTRSollredM2 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37F8` (14328 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c2_startmodtrsollred", 0x37F8, 1, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x37F8;1;0.1;true
```

---

### Adresse `0x37F9` (dezimal: 14329)

#### 1. KF9_KonfiEndeModTRSollredM2 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x37F9` (14329 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c2_end_modtrsollred", 0x37F9, 1, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x37F9;1;0.1;true
```

---

### Adresse `0x3904` (dezimal: 14596)

#### 1. Status_2_M2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x3904` (14596 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `6` = nicht vorhanden
- `5` = Referenzfehler
- `4` = Referenzfehler
- `3` = Referenzfehler
- `2` = nicht vorhanden
- `1` = Kurzschluss
- `0` = OK

**Poll-List Eintrag:**

```python
("c2_status", 0x3904, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x3904;1;1;false
```

---

### Adresse `0x3906` (dezimal: 14598)

#### 1. HK_PumpenzustandM2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x3906` (14598 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("c2_pump_nzustand_active", 0x3906, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x3906;1;'bool'
```

---

## Heizkreis 3 (M3)

### Adresse `0x4009` (dezimal: 16393)

#### 1. 0x4009 [U pro min]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x4009` (16393 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | U pro min |

**Poll-List Eintrag:**

```python
("0x4009", 0x4009, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x4009;1;1;false
```

---

### Adresse `0x401A` (dezimal: 16410)

#### 1. 0x401A

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x401A` (16410 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("0x401a", 0x401A, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x401A;1;1;false
```

---

### Adresse `0x401C` (dezimal: 16412)

#### 1. 0x401C [Pkt]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x401C` (16412 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Pkt |

**Poll-List Eintrag:**

```python
("0x401c", 0x401C, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x401C;1;1;false
```

---

### Adresse `0x401D` (dezimal: 16413)

#### 1. 0x401D

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x401D` (16413 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("0x401d", 0x401D, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x401D;1;1;false
```

---

### Adresse `0x4302` (dezimal: 17154)

#### 1. BedienSparbetriebM3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x4302` (17154 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("c3_economy_active", 0x4302, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x4302;1;'bool'
```

---

### Adresse `0x4303` (dezimal: 17155)

#### 1. BedienPartybetriebM3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x4303` (17155 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("c3_party_active", 0x4303, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x4303;1;'bool'
```

---

### Adresse `0x4309` (dezimal: 17161)

#### 1. FerienBeginnM3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x4309` (17161 dezimal) |
| Länge | 8 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'vdatetime' |

**Poll-List Eintrag:**

```python
("c3_vacation_start", 0x4309, 8, 'vdatetime'),
```

**Telnet-Lesebefehl:**

```bash
read;0x4309;8;'vdatetime'
```

---

### Adresse `0x4311` (dezimal: 17169)

#### 1. FerienEndeM3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x4311` (17169 dezimal) |
| Länge | 8 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'vdatetime' |

**Poll-List Eintrag:**

```python
("c3_vacation_end", 0x4311, 8, 'vdatetime'),
```

**Telnet-Lesebefehl:**

```bash
read;0x4311;8;'vdatetime'
```

---

### Adresse `4323` (dezimal: 17187)

#### 1. BedienteilBA_GWGM3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `4323` (17187 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = Abschalt
- `1` = Nur WW
- `2` = Heizen + WW
- `3` = Dauernd Reduziert
- `4` = Dauernd Normal

**Poll-List Eintrag:**

```python
("c3_mode", 4323, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;4323;1;1;false
```

---

### Adresse `0x4330` (dezimal: 17200)

#### 1. NRx_PartybetriebM3_D

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x4330` (17200 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("c3_party_active", 0x4330, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x4330;1;'bool'
```

---

### Adresse `0x4331` (dezimal: 17201)

#### 1. NRx_SparbetriebM3_D

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x4331` (17201 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("c3_economy_active", 0x4331, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x4331;1;'bool'
```

---

### Adresse `0x4500` (dezimal: 17664)

⚠️ **Mehrere Werte an dieser Adresse** (max. 33 Bytes lesbar)

```bash
read;0x4500;33;'raw'
```

#### 1. HK_AktuelleBetriebsartM3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x4500` (17664 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = Abschaltbetrieb
- `1` = Reduzierter Betrieb
- `2` = Normalbetrieb
- `3` = Normalbetrieb

**Poll-List Eintrag:**

```python
("c3_mode_actual", 0x4500, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x4500;1;1;false
```

---

#### 2. HK_Frostgefahr_aktivM3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x4500` (17664 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = inaktiv
- `1` = aktiv

**Poll-List Eintrag:**

```python
("c3_frost_gefahr_active", 0x4500, 2, 'b:1', 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x4500;2;'b:1';'bool'
```

---

#### 3. HK_RaumsolltemperaturaktuellM3 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x4500` (17664 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c3_setpoint_actual", 0x4500, 4, 'b:2:3', 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x4500;4;'b:2:3';0.1;true
```

---

### Adresse `0x4521` (dezimal: 17697)

#### 1. HK_ReglervarianteM3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x4521` (17697 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = Konstantregelung
- `1` = VT-Soll-Vorgabe ueber LON
- `2` = Witterungsgefuehrte Regelung
- `3` = Raumregelung
- `4` = Estrichprogramm aktiv
- `5` = Heizkreis nicht vorhanden

**Poll-List Eintrag:**

```python
("c3_reglervariante", 0x4521, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x4521;1;1;false
```

---

### Adresse `0x4535` (dezimal: 17717)

#### 1. HK_FerienbetriebM3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x4535` (17717 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = inaktiv
- `1` = aktiv

**Poll-List Eintrag:**

```python
("c3_vacation_mode_active", 0x4535, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x4535;1;'bool'
```

---

### Adresse `0x4549` (dezimal: 17737)

#### 1. ExtBetriebsartenumschaltung_M3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x4549` (17737 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("c3_extbetriebsartenumschaltung_active", 0x4549, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x4549;1;'bool'
```

---

### Adresse `0x47A0` (dezimal: 18336)

#### 1. KA0_KonfiKennungFBM3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47A0` (18336 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `3`
- `4`
- `0`
- `1`
- `2`

**Poll-List Eintrag:**

```python
("c3_type_remote_control", 0x47A0, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x47A0;1;1;false
```

---

### Adresse `0x47A1` (dezimal: 18337)

#### 1. KA1_GWG_Sperren_FB_HK3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47A1` (18337 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("hk3_active", 0x47A1, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x47A1;1;'bool'
```

---

### Adresse `0x47A2` (dezimal: 18338)

#### 1. KA2_KonfiSpeichervorrangM3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47A2` (18338 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 kein Speichervorrang
- `1` = 1 Vorrang auf Mischer
- `2` = 2 Speichervorrang
- `3` = 3 gleitender Vorrang
- `4` = 4 gleitender Vorrang
- `5` = 5 gleitender Vorrang
- `6` = 6 gleitender Vorrang
- `7` = 7 gleitender Vorrang
- `8` = 8 gleitender Vorrang
- `9` = 9 gleitender Vorrang
- `10` = 10 gleitender Vorrang
- `11` = 11 gleitender Vorrang
- `12` = 12 gleitender Vorrang
- `13` = 13 gleitender Vorrang
- `14` = 14 gleitender Vorrang
- `15` = 15 gleitender Vorrang

**Poll-List Eintrag:**

```python
("c3_storage_vorrang", 0x47A2, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x47A2;1;1;false
```

---

### Adresse `0x47A3` (dezimal: 18339)

#### 1. KA3_KonfiFrostgrenzeM3 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47A3` (18339 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c3_frost_limit", 0x47A3, 1, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x47A3;1;0.1;true
```

---

### Adresse `0x47A5` (dezimal: 18341)

#### 1. KA5_KonfSommersparSchaltschwelleM3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47A5` (18341 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 ohne HPL-Funktion
- `1` = 1 AT > RTsoll + 5 K
- `2` = 2 AT > RTsoll + 4 K
- `3` = 3 AT > RTsoll + 3 K
- `4` = 4 AT > RTsoll + 2 K
- `5` = 5 AT > RTsoll + 1 K
- `6` = 6 AT > RTsoll
- `7` = 7 AT > RTsoll - 1 K
- `8` = 8 AT > RTsoll - 2 K
- `9` = 9 AT > RTsoll - 3 K
- `10` = 10 AT > RTsoll - 4 K
- `11` = 11 AT > RTsoll - 5 K
- `12` = 12 AT > RTsoll - 6 K
- `13` = 13 AT > RTsoll - 7 K
- `14` = 14 AT > RTsoll - 8 K
- `15` = 15 AT > RTsoll - 9 K

**Poll-List Eintrag:**

```python
("c3_summer_eco_threshold", 0x47A5, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x47A5;1;1;false
```

---

### Adresse `0x47A6` (dezimal: 18342)

#### 1. KA6_KonfiAbsolutSommersparM3 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47A6` (18342 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c3_summer_eco", 0x47A6, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x47A6;1;1;false
```

---

### Adresse `0x47A7` (dezimal: 18343)

#### 1. KA7_KonfiMischersparfunktionM3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47A7` (18343 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("c3_mixer_economy_funktion_active", 0x47A7, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x47A7;1;'bool'
```

---

### Adresse `0x47A8` (dezimal: 18344)

#### 1. KA8_KonfiWirkung_aufPumpe

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47A8` (18344 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 ohne
- `1` = 1 M2 setzt Anforderung an Int.Pumpe

**Poll-List Eintrag:**

```python
("wirkung_aufpumpe", 0x47A8, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x47A8;1;1;false
```

---

### Adresse `0x47A9` (dezimal: 18345)

#### 1. KA9_KonfiHKpumpeBeiReduziertM3 [Minuten]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47A9` (18345 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Minuten |

**Poll-List Eintrag:**

```python
("c3_hkpumpebeireduziert", 0x47A9, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x47A9;1;1;false
```

---

### Adresse `0x47B0` (dezimal: 18352)

#### 1. KB0_KonfiRaumaufschaltungM3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47B0` (18352 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 WS - WS
- `1` = 1 WS - RS
- `2` = 2 RS - WS
- `3` = 3 RS - RS

**Poll-List Eintrag:**

```python
("c3_room_aufschaltung", 0x47B0, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x47B0;1;1;false
```

---

### Adresse `0x47B2` (dezimal: 18354)

#### 1. KB2_KonfiRaumeinflussM3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47B2` (18354 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("c3_room_on_fluss", 0x47B2, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x47B2;1;1;false
```

---

### Adresse `0x47B5` (dezimal: 18357)

#### 1. KB5_KonfiRaumSommerspar_GWGM3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47B5` (18357 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("c3_summer_eco", 0x47B5, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x47B5;1;1;false
```

---

### Adresse `0x47C5` (dezimal: 18373)

#### 1. KC5_KonfiMinimalbegrenzungM3 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47C5` (18373 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c3_min_imalbegrenzung", 0x47C5, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x47C5;1;1;false
```

---

### Adresse `0x47C6` (dezimal: 18374)

⚠️ **Mehrere Werte an dieser Adresse** (max. 13 Bytes lesbar)

```bash
read;0x47C6;13;'raw'
```

#### 1. KC6_KonfiMaxbegrenzung_VT_SollwertM3 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47C6` (18374 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c3_max_begrenzung_setpoint", 0x47C6, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x47C6;1;1;false
```

---

#### 2. KC6_KonfiMaximalbegrenzung_VT_SollwertM3 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47C6` (18374 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c3_max_imalbegrenzung_setpoint", 0x47C6, 2, 'b:1', 1),
```

**Telnet-Lesebefehl:**

```bash
read;0x47C6;2;'b:1';1;false
```

---

### Adresse `0x47D3` (dezimal: 18387)

#### 1. KD3_KonfiNeigungM3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47D3` (18387 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Float (signed) |
| Skalierung | 0.1 |

**Poll-List Eintrag:**

```python
("c3_slope", 0x47D3, 1, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x47D3;1;0.1;true
```

---

### Adresse `0x47D4` (dezimal: 18388)

#### 1. KD4_KonfiNiveauM3 [K]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47D4` (18388 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | K |

**Poll-List Eintrag:**

```python
("c3_level", 0x47D4, 1, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x47D4;1;0.1;true
```

---

### Adresse `0x47D5` (dezimal: 18389)

#### 1. KD5_WirkungExtBA_UmschaltungM3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47D5` (18389 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = Abschalt-Reduziert
- `1` = Heizbetrieb

**Poll-List Eintrag:**

```python
("c3_switching_ung", 0x47D5, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x47D5;1;1;false
```

---

### Adresse `0x47D6` (dezimal: 18390)

#### 1. KD6_GWG_HKP3_Funktion_ExtSperren

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47D6` (18390 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = Pumpe in Regelbetrieb
- `1` = Pumpe zwangsweise ausschalten
- `2` = Pumpe zwangsweise einschalten

**Poll-List Eintrag:**

```python
("extsperren", 0x47D6, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x47D6;1;1;false
```

---

### Adresse `0x47D7` (dezimal: 18391)

#### 1. KD7_GWG_HKP3_Funktion_ExtAnforderung

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47D7` (18391 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `2` = Pumpe zwangsweise einschalten
- `1` = Pumpe zwangsweise ausschalten
- `0` = Pumpe in Regelbetrieb

**Poll-List Eintrag:**

```python
("extanforderung", 0x47D7, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x47D7;1;1;false
```

---

### Adresse `0x47D8` (dezimal: 18392)

#### 1. KD8_GWG_HK3_Zuordnung_BA_auf_DigEingang

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47D8` (18392 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `3` = BA-Umschaltung über EA1 Eingang 3
- `0` = Keine Betriebsartenumschaltung
- `1` = BA-Umschaltung über EA1 / ext AE Eingang 1
- `2` = BA-Umschaltung über EA1 / ext AE Eingang 2

**Poll-List Eintrag:**

```python
("digeingang", 0x47D8, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x47D8;1;1;false
```

---

### Adresse `0x47E2` (dezimal: 18402)

#### 1. KE2_KonfiRT_KorrekturFernbedienungM3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47E2` (18402 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("c3_korrekturfernbedienung", 0x47E2, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x47E2;1;1;false
```

---

### Adresse `0x47E5` (dezimal: 18405)

#### 1. KE5_KonfiKennung_D_PumpeM3_GWG

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47E5` (18405 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 stufig
- `1` = 1 drehzahlgeregelt

**Poll-List Eintrag:**

```python
("c3_type_pump", 0x47E5, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x47E5;1;1;false
```

---

### Adresse `0x47E6` (dezimal: 18406)

#### 1. KE6_KonfiMaxDrehzahlM3_GWG [Prozent]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47E6` (18406 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Prozent |

**Poll-List Eintrag:**

```python
("c3_max_speed", 0x47E6, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x47E6;1;1;false
```

---

### Adresse `0x47E7` (dezimal: 18407)

#### 1. KE7_KonfiDPumpeMinDrehzahlM3 [Prozent]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47E7` (18407 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Prozent |

**Poll-List Eintrag:**

```python
("c3_pump_speed", 0x47E7, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x47E7;1;1;false
```

---

### Adresse `0x47E8` (dezimal: 18408)

#### 1. KE8_KonfiDPumpeDrehzahlNebenbetriebM3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47E8` (18408 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = Minimal
- `1` = Reduziert

**Poll-List Eintrag:**

```python
("c3_pump_speed", 0x47E8, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x47E8;1;1;false
```

---

### Adresse `0x47E9` (dezimal: 18409)

#### 1. KE9_KonfiDPumpeMinDrehzahlReduziertM3 [Prozent]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47E9` (18409 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Prozent |

**Poll-List Eintrag:**

```python
("c3_pump_speed", 0x47E9, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x47E9;1;1;false
```

---

### Adresse `0x47F2` (dezimal: 18418)

#### 1. KF2_KonfiPartyzeitM3 [Stunden]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47F2` (18418 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Stunden |

**Poll-List Eintrag:**

```python
("c3_party_time", 0x47F2, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x47F2;1;1;false
```

---

### Adresse `0x47F8` (dezimal: 18424)

#### 1. KF8_KonfiStartModTRSollredM3 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47F8` (18424 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c3_startmodtrsollred", 0x47F8, 1, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x47F8;1;0.1;true
```

---

### Adresse `0x47F9` (dezimal: 18425)

#### 1. KF9_KonfiEndeModTRSollredM3 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x47F9` (18425 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c3_end_modtrsollred", 0x47F9, 1, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x47F9;1;0.1;true
```

---

### Adresse `0x4904` (dezimal: 18692)

#### 1. Status_2_M3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x4904` (18692 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = OK
- `1` = Kurzschluss
- `2` = nicht vorhanden
- `3` = Referenzfehler
- `4` = Referenzfehler
- `5` = Referenzfehler
- `6` = nicht vorhanden

**Poll-List Eintrag:**

```python
("c3_status", 0x4904, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x4904;1;1;false
```

---

### Adresse `0x4906` (dezimal: 18694)

#### 1. HK_PumpenzustandM3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x4906` (18694 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("c3_pump_nzustand_active", 0x4906, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x4906;1;'bool'
```

---

## Warmwasser

### Adresse `0x650A` (dezimal: 25866)

#### 1. WW_Status_NR1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x650A` (25866 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = Ladung inaktiv
- `1` = in Ladung
- `2` = im Nachlauf

**Poll-List Eintrag:**

```python
("hw_status_nr1", 0x650A, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x650A;1;1;false
```

---

### Adresse `0x6513` (dezimal: 25875)

#### 1. Speicherladepumpe

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x6513` (25875 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("storage_ladepumpe_active", 0x6513, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x6513;1;'bool'
```

---

### Adresse `0x6515` (dezimal: 25877)

#### 1. Zirkulationspumpe

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x6515` (25877 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("zirkulationspumpe_active", 0x6515, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x6515;1;'bool'
```

---

### Adresse `0x6551` (dezimal: 25937)

#### 1. SolarNachlade

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x6551` (25937 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = inaktiv
- `1` = aktiv

**Poll-List Eintrag:**

```python
("solar_nachlade_active", 0x6551, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x6551;1;'bool'
```

---

### Adresse `0x6552` (dezimal: 25938)

#### 1. SolarPumpe

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x6552` (25938 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("pump_active", 0x6552, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x6552;1;'bool'
```

---

### Adresse `0x6560` (dezimal: 25952)

#### 1. SolarWaerme [kWh]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x6560` (25952 dezimal) |
| Länge | 4 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | kWh |

**Poll-List Eintrag:**

```python
("solar_energy", 0x6560, 4, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x6560;4;1;false
```

---

### Adresse `0x6568` (dezimal: 25960)

#### 1. SolarStunden [Stunden]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x6568` (25960 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Stunden |

**Poll-List Eintrag:**

```python
("solar_hours", 0x6568, 2, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x6568;2;1;false
```

---

### Adresse `0x6759` (dezimal: 26457)

#### 1. K59_KonfiWW_EinschaltOffset [K]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x6759` (26457 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | K |

**Mögliche Werte:**

- `0` = 2 ?  K unter Soll
- `1` = 1 K unter Soll
- `2` = 2 K unter Soll
- `3` = 3 K unter Soll
- `4` = 4 K unter Soll
- `5` = 5 K unter Soll
- `6` = 6 K unter Soll
- `7` = 7 K unter Soll
- `8` = 8 K unter Soll
- `9` = 9 K unter Soll
- `10` = 10 K unter Soll

**Poll-List Eintrag:**

```python
("hw_on_schaltoffset", 0x6759, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x6759;1;1;false
```

---

### Adresse `0x675B` (dezimal: 26459)

#### 1. K5B_KonfiAnbindungSpeicher

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x675B` (26459 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 vor Weiche
- `1` = 1 hinter Weiche

**Poll-List Eintrag:**

```python
("anbindungspeicher", 0x675B, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x675B;1;1;false
```

---

### Adresse `0x675E` (dezimal: 26462)

#### 1. K5E_GWG_Ext_Sperren_SLP

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x675E` (26462 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = Pumpe in Regelbetrieb
- `1` = Pumpe zwangsweise ausschalten
- `2` = Pumpe zwangsweise einschalten

**Poll-List Eintrag:**

```python
("slp", 0x675E, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x675E;1;1;false
```

---

### Adresse `0x675F` (dezimal: 26463)

#### 1. K5F_GWG_Ext_Anfordern_SLP

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x675F` (26463 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `2` = Pumpe zwangsweise einschalten
- `1` = Pumpe zwangsweise ausschalten
- `0` = Pumpe in Regelbetrieb

**Poll-List Eintrag:**

```python
("slp", 0x675F, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x675F;1;1;false
```

---

### Adresse `0x6760` (dezimal: 26464)

#### 1. K60_KonfiWW_GWG_KesselOffset [K]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x6760` (26464 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Float (signed) |
| Skalierung | 1 |
| Einheit | K |

**Poll-List Eintrag:**

```python
("hw_boiler_offset", 0x6760, 1, 1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x6760;1;1;true
```

---

### Adresse `0x6762` (dezimal: 26466)

#### 1. K62_KonfiLpumpeNachlauf_GWG [Minuten]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x6762` (26466 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Minuten |

**Poll-List Eintrag:**

```python
("system_lpumpenachlauf", 0x6762, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x6762;1;1;false
```

---

### Adresse `0x6765` (dezimal: 26469)

#### 1. K65_KonfibauartUmschaltventil

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x6765` (26469 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 ohne
- `1` = 1 Viessmann Ventil
- `2` = 2 Wilo Ventil
- `3` = 3 Grundfos Ventil

**Poll-List Eintrag:**

```python
("mode_uartumschaltventil", 0x6765, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x6765;1;1;false
```

---

### Adresse `0x6767` (dezimal: 26471)

#### 1. K67_KonfiWW_Soll3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x6767` (26471 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("hw_setpoint", 0x6767, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x6767;1;1;false
```

---

### Adresse `0x676C` (dezimal: 26476)

#### 1. K6C_KonfiDrehzahlWW [Prozent]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x676C` (26476 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Prozent |

**Poll-List Eintrag:**

```python
("hw_speed", 0x676C, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x676C;1;1;false
```

---

### Adresse `0x676D` (dezimal: 26477)

#### 1. K6D_KonfiAnzapffunktion

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x676D` (26477 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("anzapffunktion", 0x676D, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x676D;1;1;false
```

---

### Adresse `0x676F` (dezimal: 26479)

#### 1. K6F_KonfiBegrenzungWW [Prozent]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x676F` (26479 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Prozent |

**Poll-List Eintrag:**

```python
("hw_begrenzung", 0x676F, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x676F;1;1;false
```

---

### Adresse `0x6771` (dezimal: 26481)

#### 1. K71_KonfiZpumpeBeiWW_Soll1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x6771` (26481 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 Regelfunktion
- `1` = 1 AUS
- `2` = 2 EIN

**Poll-List Eintrag:**

```python
("hw_zpumpebei_setpoint", 0x6771, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x6771;1;1;false
```

---

### Adresse `0x6772` (dezimal: 26482)

#### 1. K72_KonfiZpumpeBeiWW_Soll2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x6772` (26482 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 Regelfunktion
- `1` = 1 AUS
- `2` = 2 EIN

**Poll-List Eintrag:**

```python
("hw_zpumpebei_setpoint", 0x6772, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x6772;1;1;false
```

---

### Adresse `0x6773` (dezimal: 26483)

#### 1. K73_KonfiZpumpeIntervallFreigabe

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x6773` (26483 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 Schaltuhr
- `1` = 1 pro Stunde
- `2` = 2 pro Stunde
- `3` = 3 pro Stunde
- `4` = 4 pro Stunde
- `5` = 5 pro Stunde
- `6` = 6 pro Stunde
- `7` = EIN

**Poll-List Eintrag:**

```python
("zpumpeintervallfreigabe", 0x6773, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x6773;1;1;false
```

---

### Adresse `0x8851` (dezimal: 34897)

#### 1. BauartWarmwasser

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x8851` (34897 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = Speicher
- `1` = Kombiwasserheizer
- `2` = Kombiwasserheizer mit Komfortsensor
- `3` = Kompaktgert 80l
- `4` = Kompaktgert 260l

**Poll-List Eintrag:**

```python
("mode_uartwarmwasser", 0x8851, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x8851;1;1;false
```

---

### Adresse `0x885C` (dezimal: 34908)

#### 1. GWG_AbsolutBegrMaxWWLeistung [Prozent]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x885C` (34908 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Prozent |

**Poll-List Eintrag:**

```python
("hw_absolutbegrmaxleistung", 0x885C, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x885C;1;1;false
```

---

## Solar

### Adresse `0x0F10` (dezimal: 3856)

#### 1. SM1_Solarpumpe_Drehzahl [Prozent]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x0F10` (3856 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Prozent |

**Poll-List Eintrag:**

```python
("solar_pump_active", 0x0F10, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x0F10;1;1;false
```

---

### Adresse `0x7754` (dezimal: 30548)

⚠️ **Mehrere Werte an dieser Adresse** (max. 34 Bytes lesbar)

```bash
read;0x7754;34;'raw'
```

#### 1. K54_Solar_GWG_2010_Info

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7754` (30548 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = nicht vorhanden
- `1` = Vitosolic 100
- `2` = Vitosolic 200
- `3` = Solarmodul SM1
- `4` = Solarmodul SM1 mit DT2

**Poll-List Eintrag:**

```python
("info", 0x7754, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x7754;1;1;false
```

---

#### 2. K54_Solar_GWG_2010

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7754` (30548 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 ohne
- `1` = 1 Vitosolic 100
- `2` = 2 Vitosolic 200
- `3` = 3 Solarmodul SM1
- `4` = 4 Solarmodul SM1 mit DT2

**Poll-List Eintrag:**

```python
("2010", 0x7754, 2, 'b:1', 1),
```

**Telnet-Lesebefehl:**

```bash
read;0x7754;2;'b:1';1;false
```

---

### Adresse `0xC000` (dezimal: 49152)

#### 1. GWG_KM_Sachnr_Solarmodul

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xC000` (49152 dezimal) |
| Länge | 7 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("system_sachnr_solar_modul", 0xC000, 7, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xC000;7;'raw'
```

---

### Adresse `0xC100` (dezimal: 49408)

#### 1. GWG_KM_Zusatzdaten_SM1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xC100` (49408 dezimal) |
| Länge | 16 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("solar_zusatzdaten", 0xC100, 16, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xC100;16;1;false
```

---

### Adresse `0xCF00` (dezimal: 52992)

#### 1. SM1_K00_Einschalt_KKPumpe [K]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF00` (52992 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | K |

**Poll-List Eintrag:**

```python
("solar_k00_on_schalt_kkpumpe", 0xCF00, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF00;1;1;false
```

---

### Adresse `0xCF01` (dezimal: 52993)

#### 1. SM1_K01_Ausschalt_KKPumpe [K]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF01` (52993 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | K |

**Poll-List Eintrag:**

```python
("solar_k01_off_schalt_kkpumpe", 0xCF01, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF01;1;1;false
```

---

### Adresse `0xCF02` (dezimal: 52994)

#### 1. SM1_K02_Drehzahlsteuerung

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF02` (52994 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0`
- `1`
- `2`

**Poll-List Eintrag:**

```python
("solar_k02_speed_steuerung", 0xCF02, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF02;1;1;false
```

---

### Adresse `0xCF03` (dezimal: 52995)

#### 1. SM1_K03_Sollwert_DT_Regler [K]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF03` (52995 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | K |

**Poll-List Eintrag:**

```python
("solar_k03_setpoint_regler", 0xCF03, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF03;1;1;false
```

---

### Adresse `0xCF04` (dezimal: 52996)

#### 1. SM1_K04_Reglerverstrkung_dT_Regler [Prozent pro K]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF04` (52996 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Prozent pro K |

**Poll-List Eintrag:**

```python
("solar_k04_reglerverstrkung_regler", 0xCF04, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF04;1;1;false
```

---

### Adresse `0xCF05` (dezimal: 52997)

#### 1. SM1_K05_Min_Pumpendrehzahl [Prozent]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF05` (52997 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Prozent |

**Poll-List Eintrag:**

```python
("solar_pump_speed", 0xCF05, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF05;1;1;false
```

---

### Adresse `0xCF06` (dezimal: 52998)

#### 1. SM1_K06_Max_Pumpendrehzahl [Prozent]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF06` (52998 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Prozent |

**Poll-List Eintrag:**

```python
("solar_pump_speed", 0xCF06, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF06;1;1;false
```

---

### Adresse `0xCF07` (dezimal: 52999)

#### 1. SM1_K07_Intervallfunktion

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF07` (52999 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0`
- `1`

**Poll-List Eintrag:**

```python
("solar_k07_intervallfunktion", 0xCF07, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF07;1;1;false
```

---

### Adresse `0xCF0A` (dezimal: 53002)

#### 1. SM1_K0A_Stagnationszeitreduzierung [K]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF0A` (53002 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | K |

**Poll-List Eintrag:**

```python
("solar_k0a_stagnationszeitreduzierung", 0xCF0A, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF0A;1;1;false
```

---

### Adresse `0xCF0C` (dezimal: 53004)

#### 1. SM1_K0C_Delta_T_berwachung

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF0C` (53004 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0`
- `1`

**Poll-List Eintrag:**

```python
("solar_k0c_delta_berwachung", 0xCF0C, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF0C;1;1;false
```

---

### Adresse `0xCF0D` (dezimal: 53005)

#### 1. SM1_K0D_Nachtzirkulationsüberwachung

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF0D` (53005 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'raw' |

**Mögliche Werte:**

- `1`

**Poll-List Eintrag:**

```python
("solar_k0d_nachtzirkulationsüberwachung", 0xCF0D, 1, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF0D;1;'raw'
```

---

### Adresse `0xCF0E` (dezimal: 53006)

#### 1. SM1_K0E_Funktionskontrolle_Solarertrag

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF0E` (53006 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0`
- `1`
- `2`

**Poll-List Eintrag:**

```python
("solar_k0e_funktionskontrolle_solar_ertrag", 0xCF0E, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF0E;1;1;false
```

---

### Adresse `0xCF0F` (dezimal: 53007)

#### 1. SM1_K0F_Volumenstrom_Max_Drehzahl [l pro min]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF0F` (53007 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | l pro min |

**Poll-List Eintrag:**

```python
("solar_k0f_volumenstrom_max_speed", 0xCF0F, 1, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF0F;1;0.1;true
```

---

### Adresse `0xCF20` (dezimal: 53024)

#### 1. SM1_K20_NRx_Erweiterte_Regelungsfunktion

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF20` (53024 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0`
- `1`
- `2`
- `3`
- `4`
- `5`
- `6`
- `7`
- `8`
- `9`

**Poll-List Eintrag:**

```python
("solar_k20_nrx_erweiterte_regelungsfunktion", 0xCF20, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF20;1;1;false
```

---

### Adresse `0xCF22` (dezimal: 53026)

#### 1. SM1_K22_NRx_Einschaltpunkt_dT2_Regler [K]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF22` (53026 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | K |

**Poll-List Eintrag:**

```python
("solar_k22_nrx_on_switching_point_dt2_regler", 0xCF22, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF22;1;1;false
```

---

### Adresse `0xCF23` (dezimal: 53027)

#### 1. SM1_K23_Ausschaltpunkt_dT2_Regler [K]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF23` (53027 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | K |

**Poll-List Eintrag:**

```python
("solar_k23_off_switching_point_dt2_regler", 0xCF23, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF23;1;1;false
```

---

### Adresse `0xCF26` (dezimal: 53030)

#### 1. SM1_K26_NRx_Pendelladung

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF26` (53030 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0`
- `1`
- `4`
- `2`
- `3`

**Poll-List Eintrag:**

```python
("solar_k26_nrx_pendelladung", 0xCF26, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF26;1;1;false
```

---

### Adresse `0xCF27` (dezimal: 53031)

#### 1. SM1_K27_NRx_Pendelladezeit [Minuten]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF27` (53031 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Minuten |

**Poll-List Eintrag:**

```python
("solar_k27_nrx_pendelladezeit", 0xCF27, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF27;1;1;false
```

---

### Adresse `0xCF28` (dezimal: 53032)

⚠️ **Mehrere Werte an dieser Adresse** (max. 8 Bytes lesbar)

```bash
read;0xCF28;8;'raw'
```

#### 1. SM1_K28_NRx_Pendelpausenzeit [Minuten]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF28` (53032 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Minuten |

**Poll-List Eintrag:**

```python
("solar_k28_nrx_pendelpausenzeit", 0xCF28, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF28;1;1;false
```

---

#### 2. SM1_K28_Pendelpausenzeit [Minuten]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF28` (53032 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Minuten |

**Poll-List Eintrag:**

```python
("solar_k28_pendelpausenzeit", 0xCF28, 2, 'b:1', 1),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF28;2;'b:1';1;false
```

---

### Adresse `0xCF30` (dezimal: 53040)

⚠️ **Mehrere Werte an dieser Adresse** (max. 96 Bytes lesbar)

```bash
read;0xCF30;96;'raw'
```

#### 1. NRx_SolarErtrag_0 [Wh]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF30` (53040 dezimal) |
| Länge | 4 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Wh |

**Poll-List Eintrag:**

```python
("solar_ertrag", 0xCF30, 4, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF30;4;0.1;true
```

---

#### 2. NRx_SolarErtrag_1 [Wh]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF30` (53040 dezimal) |
| Länge | 4 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Wh |

**Poll-List Eintrag:**

```python
("solar_ertrag", 0xCF30, 8, 'b:4:7', 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF30;8;'b:4:7';0.1;true
```

---

#### 3. NRx_SolarErtrag_2 [Wh]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF30` (53040 dezimal) |
| Länge | 4 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Wh |

**Poll-List Eintrag:**

```python
("solar_ertrag", 0xCF30, 12, 'b:8:11', 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF30;12;'b:8:11';0.1;true
```

---

#### 4. NRx_SolarErtrag_3 [Wh]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF30` (53040 dezimal) |
| Länge | 4 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Wh |

**Poll-List Eintrag:**

```python
("solar_ertrag", 0xCF30, 16, 'b:12:15', 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF30;16;'b:12:15';0.1;true
```

---

#### 5. NRx_SolarErtrag_4 [Wh]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF30` (53040 dezimal) |
| Länge | 4 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Wh |

**Poll-List Eintrag:**

```python
("solar_ertrag", 0xCF30, 20, 'b:16:19', 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF30;20;'b:16:19';0.1;true
```

---

#### 6. NRx_SolarErtrag_5 [Wh]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF30` (53040 dezimal) |
| Länge | 4 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Wh |

**Poll-List Eintrag:**

```python
("solar_ertrag", 0xCF30, 24, 'b:20:23', 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF30;24;'b:20:23';0.1;true
```

---

#### 7. NRx_SolarErtrag_6 [Wh]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF30` (53040 dezimal) |
| Länge | 4 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Wh |

**Poll-List Eintrag:**

```python
("solar_ertrag", 0xCF30, 28, 'b:24:27', 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF30;28;'b:24:27';0.1;true
```

---

#### 8. NRx_SolarErtrag_7 [Wh]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF30` (53040 dezimal) |
| Länge | 4 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Wh |

**Poll-List Eintrag:**

```python
("solar_ertrag", 0xCF30, 32, 'b:28:31', 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF30;32;'b:28:31';0.1;true
```

---

### Adresse `0xCF90` (dezimal: 53136)

⚠️ **Mehrere Werte an dieser Adresse** (max. 8304 Bytes lesbar)

```bash
read;0xCF90;8304;'raw'
```

#### 1. SM1_DigitalAusgang_22_Status_GWG

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF90` (53136 dezimal) |
| Länge | 20 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0: Verwendet
- `1` = 1: nicht verwendet

**Poll-List Eintrag:**

```python
("solar_digitalausgang_status", 0xCF90, 20, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF90;20;1;false
```

---

#### 2. SM1_Sensor_10_Status_GWG

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF90` (53136 dezimal) |
| Länge | 20 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = Sensor ok
- `1` = Kurzschluss
- `128` = Nicht verwendet
- `2` = Unterbrechung

**Poll-List Eintrag:**

```python
("solar_sensor_status", 0xCF90, 40, 'b:20:39', 1),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF90;40;'b:20:39';1;false
```

---

#### 3. SM1_Sensor_10_Status_Verwendet_GWG

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF90` (53136 dezimal) |
| Länge | 20 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0: Verwendet
- `1` = 1: nicht verwendet

**Poll-List Eintrag:**

```python
("solar_sensor_status_verwendet", 0xCF90, 60, 'b:40:59', 1),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF90;60;'b:40:59';1;false
```

---

#### 4. SM1_Sensor_7_Status_GWG

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF90` (53136 dezimal) |
| Länge | 20 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `128` = Nicht verwendet
- `2` = Unterbrechung
- `1` = Kurzschluss
- `0` = Sensor ok

**Poll-List Eintrag:**

```python
("solar_sensor_status", 0xCF90, 80, 'b:60:79', 1),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF90;80;'b:60:79';1;false
```

---

#### 5. SM1_Sensor_7_Status_Verwendet_GWG

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF90` (53136 dezimal) |
| Länge | 20 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0: Verwendet
- `1` = 1: nicht verwendet

**Poll-List Eintrag:**

```python
("solar_sensor_status_verwendet", 0xCF90, 100, 'b:80:99', 1),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF90;100;'b:80:99';1;false
```

---

#### 6. SM1_DigitalAusgang_22_GWG_Laufzeit [Stunden]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF90` (53136 dezimal) |
| Länge | 4 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 0.00027777778 |
| Einheit | Stunden |

**Poll-List Eintrag:**

```python
("solar_digitalausgang_laufzeit", 0xCF90, 104, 'b:100:103', 0.00027777778),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF90;104;'b:100:103';0.00027777778;false
```

---

#### 7. SM1_DigitalAusgang_22_GWG

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF90` (53136 dezimal) |
| Länge | 4 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0`
- `1`

**Poll-List Eintrag:**

```python
("solar_digitalausgang", 0xCF90, 108, 'b:104:107', 1),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF90;108;'b:104:107';1;false
```

---

#### 8. SM1_Sensor_10_GWG [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF90` (53136 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("solar_sensor", 0xCF90, 110, 'b:108:109', 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF90;110;'b:108:109';0.1;true
```

---

#### 9. SM1_Sensor_7_GWG [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xCF90` (53136 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("solar_sensor", 0xCF90, 112, 'b:110:111', 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0xCF90;112;'b:110:111';0.1;true
```

---

## Brenner

### Adresse `0x0886` (dezimal: 2182)

#### 1. BetriebsstundenBrenner1 [Stunden]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x0886` (2182 dezimal) |
| Länge | 4 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 0.00027777778 |
| Einheit | Stunden |

**Poll-List Eintrag:**

```python
("operating_hours", 0x0886, 4, 0.00027777778, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x0886;4;0.00027777778;false
```

---

### Adresse `0x08A7` (dezimal: 2215)

⚠️ **Mehrere Werte an dieser Adresse** (max. 57 Bytes lesbar)

```bash
read;0x08A7;57;'raw'
```

#### 1. BetriebsstundenBrennerResetGWG [Stunden]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x08A7` (2215 dezimal) |
| Länge | 4 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 0.00027777778 |
| Einheit | Stunden |

**Poll-List Eintrag:**

```python
("system_operating_hours", 0x08A7, 4, 0.00027777778, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x08A7;4;0.00027777778;false
```

---

#### 2. BetriebsstundenBrennerBedienungGWG [Stunden]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x08A7` (2215 dezimal) |
| Länge | 4 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 0.00027777778 |
| Einheit | Stunden |

**Poll-List Eintrag:**

```python
("system_operating_hours", 0x08A7, 8, 'b:4:7', 0.00027777778),
```

**Telnet-Lesebefehl:**

```bash
read;0x08A7;8;'b:4:7';0.00027777778;false
```

---

### Adresse `0x5721` (dezimal: 22305)

#### 1. K21_KonfiBetriebsstdBrenner_Wartung [Stunden]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x5721` (22305 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Stunden |

**Poll-List Eintrag:**

```python
("operation_sstdbrenner_wartung", 0x5721, 1, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x5721;1;0.1;true
```

---

### Adresse `0x7570` (dezimal: 30064)

#### 1. LetzteBrennerWartung [Stunden]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7570` (30064 dezimal) |
| Länge | 4 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Stunden |

**Poll-List Eintrag:**

```python
("letztebrennerwartung", 0x7570, 4, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x7570;4;0.1;true
```

---

### Adresse `0x8853` (dezimal: 34899)

#### 1. GWG_8853_Brennertyp

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x8853` (34899 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `1` = zweistufiger Brenner
- `2` = modulierender Brenner
- `0` = einstufiger Brenner

**Poll-List Eintrag:**

```python
("system_8853_burner_typ", 0x8853, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x8853;1;1;false
```

---

## Pumpen und Relais

### Adresse `0x0842` (dezimal: 2114)

#### 1. RelaisK12

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x0842` (2114 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("relay_active", 0x0842, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x0842;1;'bool'
```

---

### Adresse `0x0A95` (dezimal: 2709)

#### 1. EA1_Relais0

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x0A95` (2709 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("c1_relay_active", 0x0A95, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x0A95;1;'bool'
```

---

### Adresse `0x0AA0` (dezimal: 2720)

#### 1. AM1_Relais0

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x0AA0` (2720 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("c1_relay_active", 0x0AA0, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x0AA0;1;'bool'
```

---

### Adresse `0x0AA1` (dezimal: 2721)

#### 1. AM1_Relais1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x0AA1` (2721 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("c1_relay_active", 0x0AA1, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x0AA1;1;'bool'
```

---

### Adresse `0x5730` (dezimal: 22320)

#### 1. K30_KennungIntPumpe

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x5730` (22320 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 stufig
- `1` = 1 drehzahlgeregelt
- `2` = 2 - Interne Pumpe drehzahlgeregelt mit Volumenstrom

**Poll-List Eintrag:**

```python
("type_intpumpe", 0x5730, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x5730;1;1;false
```

---

### Adresse `0x5731` (dezimal: 22321)

#### 1. K31_DrehzahlIntPumpe

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x5731` (22321 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("pump_speed", 0x5731, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x5731;1;1;false
```

---

### Adresse `0x7500` (dezimal: 29952)

#### 1. RelaistestGWG2010

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7500` (29952 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = INAKTIV
- `1` = ALLE PASSIV
- `2` = BRENNER MIN LEISTUNG
- `3` = BRENNER MAX LEISTUNG
- `4` = INTERNE PUMPE
- `5` = VENTIL HEIZEN
- `6` = VENTIL MITTE
- `7` = VENTIL WARMWASSER
- `40` = HEIZKREISPUMPE M2
- `41` = MISCHER M2 AUF
- `42` = MISCHER M2 ZU
- `11` = AE INTERN RELAIS K12
- `12` = AE EXTERN HKP
- `13` = AE EXTERN SLP
- `14` = AE EXTERN ZP
- `15` = AE EXTERN SAMMELSTRUNG
- `56` = Heizkreispumpe 3
- `57` = Mischer AUF
- `58` = Mischer HK3 ZU
- `196` = Ausgang 1 Solarmodul
- `197` = Ausgang 1 Solarmodul Min.
- `198` = Ausgang 1 Solarmodul Max.
- `199` = Ausgang 2 Solarmodul EIN

**Poll-List Eintrag:**

```python
("system_relay", 0x7500, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x7500;1;1;false
```

---

### Adresse `0x7660` (dezimal: 30304)

⚠️ **Mehrere Werte an dieser Adresse** (max. 3 Bytes lesbar)

```bash
read;0x7660;3;'raw'
```

#### 1. DigitalAusgang_InternePumpe

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7660` (30304 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN
- `2` = AUS
- `3` = EIN

**Poll-List Eintrag:**

```python
("digitalausgang_internal_epumpe", 0x7660, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x7660;1;1;false
```

---

#### 2. InternePumpeDrehzahl [Prozent]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7660` (30304 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Prozent |

**Poll-List Eintrag:**

```python
("pump_speed", 0x7660, 2, 'b:1', 1),
```

**Telnet-Lesebefehl:**

```bash
read;0x7660;2;'b:1';1;false
```

---

### Adresse `0x773E` (dezimal: 30526)

#### 1. K3E_GWG_Funktion_intPumpe_ExtSperren

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x773E` (30526 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `2` = Pumpe zwangsweise einschalten
- `0` = Pumpe in Regelbetrieb
- `1` = Pumpe zwangsweise ausschalten

**Poll-List Eintrag:**

```python
("extsperren", 0x773E, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x773E;1;1;false
```

---

### Adresse `773F` (dezimal: 30527)

#### 1. K3F_GWG_Funktion_intPumpe_ExtAnforder

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `773F` (30527 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `1` = Pumpe zwangsweise ausschalten
- `0` = Pumpe in Regelbetrieb
- `2` = Pumpe zwangsweise einschalten

**Poll-List Eintrag:**

```python
("extanforder", 773F, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;773F;1;1;false
```

---

### Adresse `0x7751` (dezimal: 30545)

#### 1. K51_KonfiHydrWeicheIntPumpe

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7751` (30545 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0`
- `1`
- `2`

**Poll-List Eintrag:**

```python
("hydrweicheintpumpe", 0x7751, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x7751;1;1;false
```

---

### Adresse `0xA152` (dezimal: 41298)

⚠️ **Mehrere Werte an dieser Adresse** (max. 435 Bytes lesbar)

```bash
read;0xA152;435;'raw'
```

#### 1. nvoRelayState_Abgas_WTPumpeGWG

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA152` (41298 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("system_nvorelaystate_abgas_wtpumpe_active", 0xA152, 2, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA152;2;'bool'
```

---

#### 2. nvoRelayState_Brenner

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA152` (41298 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("nvorelaystate_burner_active", 0xA152, 4, 'b:2', 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA152;4;'b:2';'bool'
```

---

#### 3. nvoRelayState_HKP1_Nachtkontakt

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA152` (41298 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("nvorelaystate_hkp1_nachtkontakt_active", 0xA152, 6, 'b:4', 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA152;6;'b:4';'bool'
```

---

#### 4. nvoRelayState_HKP1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA152` (41298 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("nvorelaystate_hkp1_active", 0xA152, 8, 'b:6', 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA152;8;'b:6';'bool'
```

---

#### 5. nvoRelayState_HKP2_Nachtkontakt

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA152` (41298 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("nvorelaystate_hkp2_nachtkontakt_active", 0xA152, 10, 'b:8', 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA152;10;'b:8';'bool'
```

---

#### 6. nvoRelayState_HKP2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA152` (41298 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("nvorelaystate_hkp2_active", 0xA152, 12, 'b:10', 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA152;12;'b:10';'bool'
```

---

#### 7. nvoRelayState_HKP3_GWG

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA152` (41298 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("system_nvorelaystate_hkp3_active", 0xA152, 14, 'b:12', 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA152;14;'b:12';'bool'
```

---

#### 8. nvoRelayState_HKP3_Nachtkontakt_GWG

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA152` (41298 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("system_nvorelaystate_hkp3_nachtkontakt_active", 0xA152, 16, 'b:14', 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA152;16;'b:14';'bool'
```

---

#### 9. nvoRelayState_Interne_Pumpe

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA152` (41298 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("nvorelaystate_internal_pump_active", 0xA152, 18, 'b:16', 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA152;18;'b:16';'bool'
```

---

#### 10. nvoRelayState_Pumpe_Ladesystem

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA152` (41298 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("nvorelaystate_pump_ladesystem_active", 0xA152, 20, 'b:18', 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA152;20;'b:18';'bool'
```

---

#### 11. nvoRelayState_Sammelstoerung

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA152` (41298 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("nvorelaystate_fault_active", 0xA152, 22, 'b:20', 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA152;22;'b:20';'bool'
```

---

#### 12. nvoRelayState_SLP

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA152` (41298 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("nvorelaystate_slp_active", 0xA152, 24, 'b:22', 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA152;24;'b:22';'bool'
```

---

#### 13. nvoRelayState_UV_Heizen

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA152` (41298 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("nvorelaystate_heizen_active", 0xA152, 26, 'b:24', 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA152;26;'b:24';'bool'
```

---

#### 14. nvoRelayState_UV_Warmwasser

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA152` (41298 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("nvorelaystate_hotwater_active", 0xA152, 28, 'b:26', 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA152;28;'b:26';'bool'
```

---

#### 15. nvoRelayState_ZP

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA152` (41298 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("nvorelaystate_active", 0xA152, 30, 'b:28', 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA152;30;'b:28';'bool'
```

---

#### 16. nvoRelayState_Zubringerpumpe

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA152` (41298 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("nvorelaystate_zubringerpumpe_active", 0xA152, 32, 'b:30', 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA152;32;'b:30';'bool'
```

---

## Bedienung und Betriebsart

### Adresse `0x7330` (dezimal: 29488)

#### 1. Bedienteil_SW_Index

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7330` (29488 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("teil_index", 0x7330, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x7330;1;1;false
```

---

### Adresse `0x773D` (dezimal: 30525)

#### 1. K3D_GWG_ZPLaufzeit_Kurzzeitbetrieb [Minuten]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x773D` (30525 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Minuten |

**Poll-List Eintrag:**

```python
("kurzzeitbetrieb", 0x773D, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x773D;1;1;false
```

---

### Adresse `0xA051` (dezimal: 41041)

⚠️ **Mehrere Werte an dieser Adresse** (max. 177 Bytes lesbar)

```bash
read;0xA051;177;'raw'
```

#### 1. BedienparameterA1M1FunktionReset

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA051` (41041 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("c1_parameterfunktionreset", 0xA051, 1, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA051;1;'raw'
```

---

#### 2. BedienparameterM2FunktionReset

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA051` (41041 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("c2_parameterfunktionreset", 0xA051, 2, 'b:1', 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA051;2;'b:1';'raw'
```

---

#### 3. BedienparameterM3FunktionReset

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA051` (41041 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("c3_parameterfunktionreset", 0xA051, 3, 'b:2', 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA051;3;'b:2';'raw'
```

---

## Externe Module

### Adresse `0x0A90` (dezimal: 2704)

#### 1. EA1_Kontakt0

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x0A90` (2704 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("c1_kontakt0_active", 0x0A90, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x0A90;1;'bool'
```

---

### Adresse `0x0A91` (dezimal: 2705)

#### 1. EA1_Kontakt1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x0A91` (2705 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("c1_kontakt1_active", 0x0A91, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x0A91;1;'bool'
```

---

### Adresse `0x0A92` (dezimal: 2706)

#### 1. EA1_Kontakt2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x0A92` (2706 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("c1_kontakt2_active", 0x0A92, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x0A92;1;'bool'
```

---

### Adresse `0x0A93` (dezimal: 2707)

#### 1. EA1_ExternSollwert0_10V [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x0A93` (2707 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("c1_external_setpoint_10v", 0x0A93, 2, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x0A93;2;0.1;true
```

---

### Adresse `0x7732` (dezimal: 30514)

#### 1. K32_GWG_Kennung_AM1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7732` (30514 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = ohne Anschlu§erweiterung AM1
- `1` = mit Anschlu§modul AM1

**Poll-List Eintrag:**

```python
("c1_a", 0x7732, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x7732;1;1;false
```

---

### Adresse `0x7733` (dezimal: 30515)

#### 1. K33_GWG_FunktionAusgang1_AM1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7733` (30515 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = Zirkulationspumpe
- `2` = Speicherladepumpe
- `1` = Pumpe direkter Heizkreis

**Poll-List Eintrag:**

```python
("c1_a", 0x7733, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x7733;1;1;false
```

---

### Adresse `0x7734` (dezimal: 30516)

#### 1. K34_GWG_FunktionAusgang2_AM1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7734` (30516 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `1` = Pumpe direkter Heizkreis
- `2` = Speicherladepumpe
- `0` = Zirkulationspumpe

**Poll-List Eintrag:**

```python
("c1_a", 0x7734, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x7734;1;1;false
```

---

### Adresse `0x7735` (dezimal: 30517)

#### 1. K35_GWG_Kennung_EA1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7735` (30517 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = ohne Anschlu§erweiterung EA1
- `1` = mit Anschlu§erweiterung EA1

**Poll-List Eintrag:**

```python
("c1_e", 0x7735, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x7735;1;1;false
```

---

### Adresse `0x7736` (dezimal: 30518)

#### 1. K36_GWG_FunktionAusgang1_EA1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7736` (30518 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = Sammelstörung
- `1` = Zubringerpumpe
- `2` = Zirkulationspumpe
- `3` = sperren Fremdgerte

**Poll-List Eintrag:**

```python
("c1_e", 0x7736, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x7736;1;1;false
```

---

### Adresse `0x773A` (dezimal: 30522)

#### 1. K3A_GWG_FunktionEingang1_EA1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x773A` (30522 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = keine Funktion
- `1` = Betriebsartenumschaltung
- `2` = externe Sollwertanforderung
- `3` = extern sperren
- `4` = extern sperren und Störmeldeeingang
- `5` = Störmeldeeingang
- `6` = Kurzzeitbetrieb Zirkulationspumpe

**Poll-List Eintrag:**

```python
("c1_e", 0x773A, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x773A;1;1;false
```

---

### Adresse `0x773B` (dezimal: 30523)

#### 1. K3B_GWG_FunktionEingang2_EA1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x773B` (30523 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `6` = Kurzzeitbetrieb Zirkulationspumpe
- `5` = Störmeldeeingang
- `4` = extern sperren und Störmeldeeingang
- `3` = extern sperren
- `2` = externe Sollwertanforderung
- `1` = Betriebsartenumschaltung
- `0` = keine Funktion

**Poll-List Eintrag:**

```python
("c1_e", 0x773B, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x773B;1;1;false
```

---

### Adresse `0x773C` (dezimal: 30524)

#### 1. K3C_GWG_FunktionEingang3_EA1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x773C` (30524 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = keine Funktion
- `1` = Betriebsartenumschaltung
- `2` = externe Sollwertanforderung
- `3` = extern sperren
- `4` = extern sperren und Störmeldeeingang
- `5` = Störmeldeeingang
- `6` = Kurzzeitbetrieb Zirkulationspumpe

**Poll-List Eintrag:**

```python
("c1_e", 0x773C, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x773C;1;1;false
```

---

### Adresse `0xC007` (dezimal: 49159)

#### 1. GWG_KM_Sachnr_EA1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xC007` (49159 dezimal) |
| Länge | 7 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("c1_sachnr", 0xC007, 7, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xC007;7;'raw'
```

---

### Adresse `0xC00E` (dezimal: 49166)

#### 1. GWG_KM_Sachnr_AM1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xC00E` (49166 dezimal) |
| Länge | 7 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("c1_sachnr", 0xC00E, 7, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xC00E;7;'raw'
```

---

### Adresse `0xC110` (dezimal: 49424)

#### 1. GWG_KM_Zusatzdaten_EA1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xC110` (49424 dezimal) |
| Länge | 16 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("c1_zusatzdaten", 0xC110, 16, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xC110;16;1;false
```

---

### Adresse `0xC120` (dezimal: 49440)

#### 1. GWG_KM_Zusatzdaten_AM1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xC120` (49440 dezimal) |
| Länge | 16 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("c1_zusatzdaten", 0xC120, 16, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xC120;16;1;false
```

---

## Fehler und Störungen

### Adresse `0x5738` (dezimal: 22328)

#### 1. K38_KonfiFehlerByteGFA

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x5738` (22328 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("ctrl_error_byte", 0x5738, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x5738;1;1;false
```

---

### Adresse `0x7590` (dezimal: 30096)

#### 1. FehlerHisFA01

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7590` (30096 dezimal) |
| Länge | 9 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("error_hisfa01", 0x7590, 9, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0x7590;9;'raw'
```

---

### Adresse `0x7599` (dezimal: 30105)

#### 1. FehlerHisFA02

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7599` (30105 dezimal) |
| Länge | 9 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("error_hisfa02", 0x7599, 9, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0x7599;9;'raw'
```

---

### Adresse `0x75A2` (dezimal: 30114)

#### 1. FehlerHisFA03

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x75A2` (30114 dezimal) |
| Länge | 9 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("error_hisfa03", 0x75A2, 9, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0x75A2;9;'raw'
```

---

### Adresse `0x75AB` (dezimal: 30123)

#### 1. FehlerHisFA04

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x75AB` (30123 dezimal) |
| Länge | 9 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("error_hisfa04", 0x75AB, 9, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0x75AB;9;'raw'
```

---

### Adresse `0x75B4` (dezimal: 30132)

#### 1. FehlerHisFA05

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x75B4` (30132 dezimal) |
| Länge | 9 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("error_hisfa05", 0x75B4, 9, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0x75B4;9;'raw'
```

---

### Adresse `0x75BD` (dezimal: 30141)

#### 1. FehlerHisFA06

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x75BD` (30141 dezimal) |
| Länge | 9 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("error_hisfa06", 0x75BD, 9, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0x75BD;9;'raw'
```

---

### Adresse `0x75C6` (dezimal: 30150)

#### 1. FehlerHisFA07

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x75C6` (30150 dezimal) |
| Länge | 9 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("error_hisfa07", 0x75C6, 9, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0x75C6;9;'raw'
```

---

### Adresse `0x75CF` (dezimal: 30159)

#### 1. FehlerHisFA08

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x75CF` (30159 dezimal) |
| Länge | 9 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("error_hisfa08", 0x75CF, 9, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0x75CF;9;'raw'
```

---

### Adresse `0x75D8` (dezimal: 30168)

#### 1. FehlerHisFA09

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x75D8` (30168 dezimal) |
| Länge | 9 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("error_hisfa09", 0x75D8, 9, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0x75D8;9;'raw'
```

---

### Adresse `0x75E1` (dezimal: 30177)

#### 1. FehlerHisFA10

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x75E1` (30177 dezimal) |
| Länge | 9 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("c1_error_hisf0", 0x75E1, 9, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0x75E1;9;'raw'
```

---

### Adresse `0x75EA` (dezimal: 30186)

#### 1. FehlerHisFA11

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x75EA` (30186 dezimal) |
| Länge | 9 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("c1_error_hisf1", 0x75EA, 9, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0x75EA;9;'raw'
```

---

### Adresse `0x75F3` (dezimal: 30195)

#### 1. FehlerHisFA12

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x75F3` (30195 dezimal) |
| Länge | 9 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("c1_error_hisf2", 0x75F3, 9, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0x75F3;9;'raw'
```

---

### Adresse `0x75FC` (dezimal: 30204)

#### 1. FehlerHisFA13

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x75FC` (30204 dezimal) |
| Länge | 9 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("c1_error_hisf3", 0x75FC, 9, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0x75FC;9;'raw'
```

---

### Adresse `0x7605` (dezimal: 30213)

#### 1. FehlerHisFA14

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7605` (30213 dezimal) |
| Länge | 9 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("c1_error_hisf4", 0x7605, 9, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0x7605;9;'raw'
```

---

### Adresse `0x760E` (dezimal: 30222)

#### 1. FehlerHisFA15

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x760E` (30222 dezimal) |
| Länge | 9 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("c1_error_hisf5", 0x760E, 9, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0x760E;9;'raw'
```

---

### Adresse `0x7617` (dezimal: 30231)

#### 1. FehlerHisFA16

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7617` (30231 dezimal) |
| Länge | 9 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("c1_error_hisf6", 0x7617, 9, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0x7617;9;'raw'
```

---

### Adresse `0x7620` (dezimal: 30240)

#### 1. FehlerHisFA17

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7620` (30240 dezimal) |
| Länge | 9 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("c1_error_hisf7", 0x7620, 9, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0x7620;9;'raw'
```

---

### Adresse `0x7629` (dezimal: 30249)

#### 1. FehlerHisFA18

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7629` (30249 dezimal) |
| Länge | 9 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("c1_error_hisf8", 0x7629, 9, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0x7629;9;'raw'
```

---

### Adresse `0x7632` (dezimal: 30258)

#### 1. FehlerHisFA19

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7632` (30258 dezimal) |
| Länge | 9 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("c1_error_hisf9", 0x7632, 9, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0x7632;9;'raw'
```

---

### Adresse `0x763B` (dezimal: 30267)

#### 1. FehlerHisFA20

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x763B` (30267 dezimal) |
| Länge | 9 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("c2_error_hisf0", 0x763B, 9, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0x763B;9;'raw'
```

---

### Adresse `0x7779` (dezimal: 30585)

#### 1. K79_KonfiFehlerManagerV100_V050_D

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7779` (30585 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("error_managerv100_v050_active", 0x7779, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x7779;1;'bool'
```

---

### Adresse `0x7780` (dezimal: 30592)

#### 1. K80_KonfiFehlerDelay [Sekunden]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7780` (30592 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Sekunden |

**Poll-List Eintrag:**

```python
("error_delay", 0x7780, 1, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x7780;1;0.1;true
```

---

### Adresse `0x778E` (dezimal: 30606)

#### 1. K8E_I2C_FehlerEEPROM_GWG

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x778E` (30606 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("system", 0x778E, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x778E;1;1;false
```

---

### Adresse `0xA029` (dezimal: 41001)

#### 1. valmRPCClearErrorHistoryTable

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA029` (41001 dezimal) |
| Länge | 0 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("valmrpcclearerrorhistorytable", 0xA029, 0, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA029;0;'raw'
```

---

### Adresse `0xA132` (dezimal: 41266)

⚠️ **Mehrere Werte an dieser Adresse** (max. 29 Bytes lesbar)

```bash
read;0xA132;29;'raw'
```

#### 1. nvoAlarm_Fehlercode

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA132` (41266 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("nvoalarm_error_code", 0xA132, 1, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA132;1;'raw'
```

---

#### 2. nvoAlarm_Fehlermanager_Teilnehmerliste

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA132` (41266 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("nvoalarm_error_manager_teilnehmerliste_active", 0xA132, 2, 'b:1', 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA132;2;'b:1';'bool'
```

---

#### 3. nvoAlarm_Fehlermanager

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA132` (41266 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("nvoalarm_error_manager_active", 0xA132, 3, 'b:2', 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA132;3;'b:2';'bool'
```

---

#### 4. nvoAlarm_Jahr

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA132` (41266 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("nvoalarm_jahr", 0xA132, 5, 'b:3', 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA132;5;'b:3';'raw'
```

---

#### 5. nvoAlarm_Minute

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA132` (41266 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("nvoalarm_min_ute", 0xA132, 6, 'b:5', 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA132;6;'b:5';'raw'
```

---

#### 6. nvoAlarm_Monat

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA132` (41266 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("nvoalarm_monat", 0xA132, 7, 'b:6', 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA132;7;'b:6';'raw'
```

---

#### 7. nvoAlarm_Nr_gestoerterTeilnehmer

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA132` (41266 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("nvoalarm_gestoerterteilnehmer", 0xA132, 8, 'b:7', 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA132;8;'b:7';'raw'
```

---

#### 8. nvoAlarm_Sekunde

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA132` (41266 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("nvoalarm_sekunde", 0xA132, 9, 'b:8', 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA132;9;'b:8';'raw'
```

---

#### 9. nvoAlarm_Stunde

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA132` (41266 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("nvoalarm_stunde", 0xA132, 10, 'b:9', 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA132;10;'b:9';'raw'
```

---

#### 10. nvoAlarm_Tag

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA132` (41266 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("nvoalarm_tag", 0xA132, 11, 'b:10', 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA132;11;'b:10';'raw'
```

---

#### 11. nvoAlarm_Teilnehmernummer

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA132` (41266 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("nvoalarm_teilnehmernummer", 0xA132, 12, 'b:11', 1),
```

**Telnet-Lesebefehl:**

```bash
read;0xA132;12;'b:11';1;false
```

---

#### 12. nvoAlarm_Veraenderung

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA132` (41266 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("nvoalarm_veraenderung_active", 0xA132, 13, 'b:12', 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA132;13;'b:12';'bool'
```

---

#### 13. nvoAlarm_Anlagennummer

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA132` (41266 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("nvoalarm_anlagennummer", 0xA132, 14, 'b:13', 1),
```

**Telnet-Lesebefehl:**

```bash
read;0xA132;14;'b:13';1;false
```

---

### Adresse `0xA395` (dezimal: 41877)

⚠️ **Mehrere Werte an dieser Adresse** (max. 43 Bytes lesbar)

```bash
read;0xA395;43;'raw'
```

#### 1. nvoProdCState_Fehler_CFDM

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA395` (41877 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("nvoprodcstate_error_cfdm_active", 0xA395, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA395;1;'bool'
```

---

#### 2. nvoProdCState_HarteSperre_CFDM

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA395` (41877 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = inaktiv
- `1` = aktiv

**Poll-List Eintrag:**

```python
("nvoprodcstate_hartesperre_cfdm_active", 0xA395, 2, 'b:1', 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA395;2;'b:1';'bool'
```

---

#### 3. nvoProdCState_SP_CFDM

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA395` (41877 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = inaktiv
- `1` = aktiv

**Poll-List Eintrag:**

```python
("nvoprodcstate_cfdm_active", 0xA395, 3, 'b:2', 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA395;3;'b:2';'bool'
```

---

#### 4. nvoProdCState_Speicher_CFDM

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA395` (41877 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = inaktiv
- `1` = aktiv

**Poll-List Eintrag:**

```python
("nvoprodcstate_storage_cfdm_active", 0xA395, 4, 'b:3', 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA395;4;'b:3';'bool'
```

---

## Sonstiges

### Adresse `0x08E0` (dezimal: 2272)

#### 1. Sachnummer

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x08E0` (2272 dezimal) |
| Länge | 7 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("sachnummer", 0x08E0, 7, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x08E0;7;1;false
```

---

### Adresse `0x0A80` (dezimal: 2688)

#### 1. AE_Eingang1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x0A80` (2688 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("on_gang1_active", 0x0A80, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x0A80;1;'bool'
```

---

### Adresse `0x0A81` (dezimal: 2689)

#### 1. AE_Eingang2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x0A81` (2689 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("on_gang2_active", 0x0A81, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x0A81;1;'bool'
```

---

### Adresse `0x0A82` (dezimal: 2690)

#### 1. ExtAE_Sammel

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x0A82` (2690 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("extae_collective_active", 0x0A82, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x0A82;1;'bool'
```

---

### Adresse `0x0A86` (dezimal: 2694)

#### 1. AE_Eingang0_10 [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x0A86` (2694 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("on_gang0", 0x0A86, 2, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x0A86;2;0.1;true
```

---

### Adresse `0x5527` (dezimal: 21799)

#### 1. Gemischte_AT [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x5527` (21799 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("gemischte", 0x5527, 2, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x5527;2;0.1;true
```

---

### Adresse `0x555A` (dezimal: 21850)

#### 1. Kesselsoll_eff [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x555A` (21850 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("eff", 0x555A, 2, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x555A;2;0.1;true
```

---

### Adresse `0x55D3` (dezimal: 21971)

⚠️ **Mehrere Werte an dieser Adresse** (max. 10 Bytes lesbar)

```bash
read;0x55D3;10;'raw'
```

#### 1. GWG_Flamme

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x55D3` (21971 dezimal) |
| Länge | 9 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("system_flamme_active", 0x55D3, 9, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x55D3;9;'bool'
```

---

#### 2. GWG_Verriegelung

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x55D3` (21971 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("system_verriegelung_active", 0x55D3, 10, 'b:9', 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x55D3;10;'b:9';'bool'
```

---

### Adresse `0x55DD` (dezimal: 21981)

#### 1. GWG_Flamme1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x55DD` (21981 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("system_flamme1_active", 0x55DD, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x55DD;1;'bool'
```

---

### Adresse `0x55FE` (dezimal: 22014)

#### 1. Nachheizunterdrueckung

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x55FE` (22014 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = inaktiv
- `1` = aktiv

**Poll-List Eintrag:**

```python
("nachheizunterdrueckung_active", 0x55FE, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x55FE;1;'bool'
```

---

### Adresse `0x5706` (dezimal: 22278)

#### 1. K06_KonfiKTMaxGWG [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x5706` (22278 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("system_ktmax", 0x5706, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x5706;1;1;false
```

---

### Adresse `0x5723` (dezimal: 22307)

#### 1. K23_KonfiZeitintervall_Wartung [Monate]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x5723` (22307 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Monate |

**Poll-List Eintrag:**

```python
("time_intervall_wartung", 0x5723, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x5723;1;1;false
```

---

### Adresse `0x5724` (dezimal: 22308)

⚠️ **Mehrere Werte an dieser Adresse** (max. 4 Bytes lesbar)

```bash
read;0x5724;4;'raw'
```

#### 1. K24_KonfiStatus_Wartung

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x5724` (22308 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = inaktiv
- `1` = aktiv

**Poll-List Eintrag:**

```python
("status_wartung_active", 0x5724, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x5724;1;'bool'
```

---

#### 2. K24_KonfiStatusWartung

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x5724` (22308 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 Grundzustand
- `1` = 1 Wartung

**Poll-List Eintrag:**

```python
("statuswartung", 0x5724, 2, 'b:1', 1),
```

**Telnet-Lesebefehl:**

```bash
read;0x5724;2;'b:1';1;false
```

---

#### 3. K24_KonfiStatusWartungFunktionReset

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x5724` (22308 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("statuswartungfunktionreset", 0x5724, 3, 'b:2', 1),
```

**Telnet-Lesebefehl:**

```bash
read;0x5724;3;'b:2';1;false
```

---

### Adresse `0x5728` (dezimal: 22312)

#### 1. K28_KonfiIntervallzuendung

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x5728` (22312 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = inaktiv
- `1` = aktiv

**Poll-List Eintrag:**

```python
("intervallzuendung_active", 0x5728, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x5728;1;'bool'
```

---

### Adresse `0x572F` (dezimal: 22319)

#### 1. K2F_KonfiEntlueftung

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x572F` (22319 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 inaktiv
- `1` = 1 Entlüftung
- `2` = 2 Befüllung

**Poll-List Eintrag:**

```python
("entlueftung", 0x572F, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x572F;1;1;false
```

---

### Adresse `0x7360` (dezimal: 29536)

#### 1. Beschriftung_HK1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7360` (29536 dezimal) |
| Länge | 40 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("beschriftung_hk1", 0x7360, 40, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0x7360;40;'raw'
```

---

### Adresse `0x738A` (dezimal: 29578)

#### 1. Beschriftung_HK2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x738A` (29578 dezimal) |
| Länge | 40 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("beschriftung_hk2", 0x738A, 40, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0x738A;40;'raw'
```

---

### Adresse `0x73B4` (dezimal: 29620)

#### 1. Beschriftung_HK3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x73B4` (29620 dezimal) |
| Länge | 40 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("beschriftung_hk3", 0x73B4, 40, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0x73B4;40;'raw'
```

---

### Adresse `0x756C` (dezimal: 30060)

#### 1. LetzteIntervallWartung [Monate]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x756C` (30060 dezimal) |
| Länge | 4 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.1 |
| Einheit | Monate |

**Poll-List Eintrag:**

```python
("letzteintervallwartung", 0x756C, 4, 0.1, True),
```

**Telnet-Lesebefehl:**

```bash
read;0x756C;4;0.1;true
```

---

### Adresse `0x7663` (dezimal: 30307)

#### 1. Ausgang_HKP_A1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7663` (30307 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `3` = EIN
- `0` = AUS
- `1` = EIN
- `2` = AUS

**Poll-List Eintrag:**

```python
("c1_off_gang_hkp", 0x7663, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x7663;1;1;false
```

---

### Adresse `0x7665` (dezimal: 30309)

#### 1. Ausgang_HKP_M2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7665` (30309 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN
- `2` = AUS
- `3` = EIN

**Poll-List Eintrag:**

```python
("c2_off_gang_hkp", 0x7665, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x7665;1;1;false
```

---

### Adresse `0x7667` (dezimal: 30311)

⚠️ **Mehrere Werte an dieser Adresse** (max. 33 Bytes lesbar)

```bash
read;0x7667;33;'raw'
```

#### 1. Ausgang_HKP_M3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7667` (30311 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `2` = AUS
- `1` = EIN
- `0` = AUS
- `3` = EIN

**Poll-List Eintrag:**

```python
("c3_off_gang_hkp", 0x7667, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x7667;1;1;false
```

---

#### 2. HKP_M3Drehzahl [Prozent]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7667` (30311 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Prozent |

**Poll-List Eintrag:**

```python
("c3_hkp_speed", 0x7667, 2, 'b:1', 1),
```

**Telnet-Lesebefehl:**

```bash
read;0x7667;2;'b:1';1;false
```

---

### Adresse `0x7700` (dezimal: 30464)

#### 1. K00_Mischererweiterung_KM

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7700` (30464 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = nicht vorhanden
- `1` = nicht vorhanden
- `2` = nicht vorhanden
- `3` = vorhanden
- `4` = vorhanden
- `5` = vorhanden
- `6` = vorhanden
- `7`
- `8`
- `9`
- `10`

**Poll-List Eintrag:**

```python
("km", 0x7700, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x7700;1;1;false
```

---

### Adresse `0x7701` (dezimal: 30465)

#### 1. K01_KonfiAnlagentypGWG

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7701` (30465 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'raw' |

**Mögliche Werte:**

- `1` = 1 Einkessel
- `2` = 2 Mehrkessel VI-Kaskade

**Poll-List Eintrag:**

```python
("system_anlagentyp", 0x7701, 1, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0x7701;1;'raw'
```

---

### Adresse `0x7750` (dezimal: 30544)

#### 1. K50_Reglervariante

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7750` (30544 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = Initialisierung
- `1` = Konstant
- `2` = Konstant mit Uhr
- `3` = Witterungsgeführt

**Poll-List Eintrag:**

```python
("reglervariante", 0x7750, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x7750;1;1;false
```

---

### Adresse `0x7752` (dezimal: 30546)

#### 1. K52_KonfiWeiche

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7752` (30546 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 nicht vorhanden
- `1` = 1 vorhanden

**Poll-List Eintrag:**

```python
("separator", 0x7752, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x7752;1;1;false
```

---

### Adresse `0x7753` (dezimal: 30547)

#### 1. K53_RangierungD

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7753` (30547 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = Sammelstörung
- `1` = Zirkulationspumpe
- `2` = ext. Heizkreispumpe
- `3` = Speicherladepumpe

**Poll-List Eintrag:**

```python
("rangierungd", 0x7753, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x7753;1;1;false
```

---

### Adresse `0x7776` (dezimal: 30582)

#### 1. K76_Kommunikationsmodul_GWG

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7776` (30582 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 ohne
- `1` = 1 LON-Modul
- `2` = 2 Kaskaden-Modul
- `3` = 3 LAN Modul

**Poll-List Eintrag:**

```python
("system", 0x7776, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x7776;1;1;false
```

---

### Adresse `0x7777` (dezimal: 30583)

#### 1. K77_KonfiVI_TeilnehmernummerV100_V300

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7777` (30583 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("teilnehmernummerv100_v300", 0x7777, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x7777;1;1;false
```

---

### Adresse `0x7778` (dezimal: 30584)

#### 1. K78_KonfiNVKommunikationLONV100GC1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7778` (30584 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 gesperrt
- `1` = 1 freigegeben

**Poll-List Eintrag:**

```python
("nvkommunikationlonv100gc1", 0x7778, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x7778;1;1;false
```

---

### Adresse `0x777B` (dezimal: 30587)

⚠️ **Mehrere Werte an dieser Adresse** (max. 4 Bytes lesbar)

```bash
read;0x777B;4;'raw'
```

#### 1. K7B_Konfi_FunktionUhrSenden

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x777B` (30587 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = nicht senden
- `1` = senden

**Poll-List Eintrag:**

```python
("funktionuhrsenden", 0x777B, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x777B;1;1;false
```

---

#### 2. K7B_KonfiFunktionUhrSenden_3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x777B` (30587 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 nicht senden
- `1` = 1 senden

**Poll-List Eintrag:**

```python
("funktionuhrsenden", 0x777B, 2, 'b:1', 1),
```

**Telnet-Lesebefehl:**

```bash
read;0x777B;2;'b:1';1;false
```

---

### Adresse `0x777F` (dezimal: 30591)

#### 1. K7F_KonfiEinfamilienhaus

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x777F` (30591 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("on_familienhaus_active", 0x777F, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0x777F;1;'bool'
```

---

### Adresse `0x7781` (dezimal: 30593)

⚠️ **Mehrere Werte an dieser Adresse** (max. 7 Bytes lesbar)

```bash
read;0x7781;7;'raw'
```

#### 1. K81_Konfi_FunktionUhr_D

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7781` (30593 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = nicht uebernehmen
- `1` = nicht uebernehmen
- `2` = nicht uebernehmen
- `3` = uebernehmen

**Poll-List Eintrag:**

```python
("funktionuhr", 0x7781, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x7781;1;1;false
```

---

#### 2. K81_KonfiFunktionUhr

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7781` (30593 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 Uhr ohne Sommerzeit
- `1` = 1 Uhr mit Sommerzeit
- `2` = 2 Funkuhr
- `3` = 3 Uhrzeit vom LON

**Poll-List Eintrag:**

```python
("funktionuhr", 0x7781, 2, 'b:1', 1),
```

**Telnet-Lesebefehl:**

```bash
read;0x7781;2;'b:1';1;false
```

---

### Adresse `0x7788` (dezimal: 30600)

#### 1. K88_KonfiCelsiusFahrenheit

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7788` (30600 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = 0 Celsius
- `1` = 1 Fahrenheit

**Poll-List Eintrag:**

```python
("celsiusfahrenheit", 0x7788, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x7788;1;1;false
```

---

### Adresse `0x778A` (dezimal: 30602)

#### 1. K8A_KonfiAnzeigebedingungenAktiv

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x778A` (30602 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | 'raw' |

**Mögliche Werte:**

- `175` = aktiv
- `176` = inaktiv

**Poll-List Eintrag:**

```python
("anzeigebedingungenaktiv", 0x778A, 1, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0x778A;1;'raw'
```

---

### Adresse `0x778B` (dezimal: 30603)

#### 1. K8B_KonfiEEPROM_Status

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x778B` (30603 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("eeprom_status", 0x778B, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x778B;1;1;false
```

---

### Adresse `0x778C` (dezimal: 30604)

#### 1. K8C_KonfiSW_StandNR_msb

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x778C` (30604 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("standnr_msb", 0x778C, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x778C;1;1;false
```

---

### Adresse `0x778D` (dezimal: 30605)

#### 1. K8D_KonfiSW_StandNR_lsb

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x778D` (30605 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("standnr_lsb", 0x778D, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x778D;1;1;false
```

---

### Adresse `0x778F` (dezimal: 30607)

#### 1. K8F_KonfiZugriffParameterKR

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x778F` (30607 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("zugriffparameterkr", 0x778F, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x778F;1;1;false
```

---

### Adresse `0x7793` (dezimal: 30611)

#### 1. K93_KonfiScotKorrekturAbgaslaenge

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7793` (30611 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("scotkorrekturabgaslaenge", 0x7793, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x7793;1;1;false
```

---

### Adresse `0x7798` (dezimal: 30616)

#### 1. K98_KonfiVI_Anlagennummer

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x7798` (30616 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("anlagennummer", 0x7798, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x7798;1;1;false
```

---

### Adresse `0x779C` (dezimal: 30620)

#### 1. K9C_KonfiReceiveHeartBeat

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x779C` (30620 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = keine Ueberwachung
- `5` = 5 Minuten
- `6` = 6 Minuten
- `7` = 7 Minuten
- `8` = 8 Minuten
- `9` = 9 Minuten
- `10` = 10 Minuten
- `11` = 11 Minuten
- `12` = 12 Minuten
- `13` = 13 Minuten
- `14` = 14 Minuten
- `15` = 15 Minuten
- `16` = 16 Minuten
- `17` = 17 Minuten
- `18` = 18 Minuten
- `19` = 19 Minuten
- `20` = 20 Minuten
- `21` = 21 Minuten
- `22` = 22 Minuten
- `23` = 23 Minuten
- `24` = 24 Minuten
- `25` = 25 Minuten
- `26` = 26 Minuten
- `27` = 27 Minuten
- `28` = 28 Minuten
- `29` = 29 Minuten
- `30` = 30 Minuten
- `31` = 31 Minuten
- `32` = 32 Minuten
- `33` = 33 Minuten
- `34` = 34 Minuten
- `35` = 35 Minuten
- `36` = 36 Minuten
- `37` = 37 Minuten
- `38` = 38 Minuten
- `39` = 39 Minuten
- `40` = 40 Minuten
- `41` = 41 Minuten
- `42` = 42 Minuten
- `43` = 43 Minuten
- `44` = 44 Minuten
- `45` = 45 Minuten
- `46` = 46 Minuten
- `47` = 47 Minuten
- `48` = 48 Minuten
- `49` = 49 Minuten
- `50` = 50 Minuten
- `51` = 51 Minuten
- `52` = 52 Minuten
- `53` = 53 Minuten
- `54` = 54 Minuten
- `55` = 55 Minuten
- `56` = 56 Minuten
- `57` = 57 Minuten
- `58` = 58 Minuten
- `59` = 59 Minuten
- `60` = 60 Minuten
- `1`
- `2`
- `3`
- `4`

**Poll-List Eintrag:**

```python
("receiveheartbeat", 0x779C, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x779C;1;1;false
```

---

### Adresse `0x779F` (dezimal: 30623)

#### 1. K9F_KonfiDTKMischerkreise [K]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x779F` (30623 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | K |

**Poll-List Eintrag:**

```python
("dtkmischerkreise", 0x779F, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x779F;1;1;false
```

---

### Adresse `0x885D` (dezimal: 34909)

#### 1. GWG_AbsolutBegrMaxHeizLeistung [Prozent]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0x885D` (34909 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |
| Einheit | Prozent |

**Poll-List Eintrag:**

```python
("system_absolutbegrmaxheizleistung", 0x885D, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0x885D;1;1;false
```

---

### Adresse `0xA000` (dezimal: 40960)

⚠️ **Mehrere Werte an dieser Adresse** (max. 9 Bytes lesbar)

```bash
read;0xA000;9;'raw'
```

#### 1. Node_Domain

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA000` (40960 dezimal) |
| Länge | 6 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("node_domain", 0xA000, 6, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xA000;6;1;false
```

---

#### 2. Node_Node

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA000` (40960 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("node", 0xA000, 7, 'b:6', 1),
```

**Telnet-Lesebefehl:**

```bash
read;0xA000;7;'b:6';1;false
```

---

#### 3. Node_Subnet

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA000` (40960 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("node_subnet", 0xA000, 8, 'b:7', 1),
```

**Telnet-Lesebefehl:**

```bash
read;0xA000;8;'b:7';1;false
```

---

### Adresse `0xA009` (dezimal: 40969)

⚠️ **Mehrere Werte an dieser Adresse** (max. 7 Bytes lesbar)

```bash
read;0xA009;7;'raw'
```

#### 1. Neuron_ID

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA009` (40969 dezimal) |
| Länge | 6 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("neuron", 0xA009, 6, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA009;6;'raw'
```

---

#### 2. vlogRPCClearMemberList [Sekunden]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA009` (40969 dezimal) |
| Länge | 0 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |
| Einheit | Sekunden |

**Poll-List Eintrag:**

```python
("vlogrpcclearmemberlist", 0xA009, 6, 'b:6', 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA009;6;'b:6';'raw'
```

---

### Adresse `0xA010` (dezimal: 40976)

#### 1. Teilnehmerliste_LON_00

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA010` (40976 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("teilnehmerliste_lon", 0xA010, 2, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA010;2;'raw'
```

---

### Adresse `0xA011` (dezimal: 40977)

#### 1. Sachnummer_LON

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA011` (40977 dezimal) |
| Länge | 7 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("sachnummer_lon", 0xA011, 7, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xA011;7;1;false
```

---

### Adresse `0xA03D` (dezimal: 41021)

#### 1. Sachnummer_87c652

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA03D` (41021 dezimal) |
| Länge | 7 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("sachnummer_87c652", 0xA03D, 7, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xA03D;7;1;false
```

---

### Adresse `0xA050` (dezimal: 41040)

#### 1. Konfi_FunktionReset_GWG

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA050` (41040 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("system", 0xA050, 1, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA050;1;'raw'
```

---

### Adresse `0xA102` (dezimal: 41218)

#### 1. nciNetConfig1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA102` (41218 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = Selfbinding
- `1` = Toolbinding
- `255` = default

**Poll-List Eintrag:**

```python
("ncinetconfig1", 0xA102, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xA102;1;1;false
```

---

### Adresse `0xA12B` (dezimal: 41259)

⚠️ **Mehrere Werte an dieser Adresse** (max. 7 Bytes lesbar)

```bash
read;0xA12B;7;'raw'
```

#### 1. nvoTimeSet_Jahr

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA12B` (41259 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("nvotimeset_jahr", 0xA12B, 2, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA12B;2;'raw'
```

---

#### 2. nvoTimeSet_Minute

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA12B` (41259 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("nvotimeset_min_ute", 0xA12B, 3, 'b:2', 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA12B;3;'b:2';'raw'
```

---

#### 3. nvoTimeSet_Monat

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA12B` (41259 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("nvotimeset_monat", 0xA12B, 4, 'b:3', 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA12B;4;'b:3';'raw'
```

---

#### 4. nvoTimeSet_Sekunde

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA12B` (41259 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("nvotimeset_sekunde", 0xA12B, 5, 'b:4', 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA12B;5;'b:4';'raw'
```

---

#### 5. nvoTimeSet_Stunde

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA12B` (41259 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("nvotimeset_stunde", 0xA12B, 6, 'b:5', 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA12B;6;'b:5';'raw'
```

---

#### 6. nvoTimeSet_Tag

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA12B` (41259 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("nvotimeset_tag", 0xA12B, 7, 'b:6', 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA12B;7;'b:6';'raw'
```

---

### Adresse `0xA305` (dezimal: 41733)

#### 1. nvoBoilerState_BLR_value [Prozent]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA305` (41733 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 0.1 |
| Einheit | Prozent |

**Poll-List Eintrag:**

```python
("nvoboilerstate_blr_value", 0xA305, 1, 0.1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xA305;1;0.1;false
```

---

### Adresse `0xA380` (dezimal: 41856)

#### 1. nviProdCmd_CFDM_state

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA380` (41856 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN
- `255` = AUTO

**Poll-List Eintrag:**

```python
("nviprodcmd_cfdm_state", 0xA380, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xA380;1;1;false
```

---

### Adresse `0xA382` (dezimal: 41858)

#### 1. nviApplicMode_CFDM

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA382` (41858 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = HVAC_AUTO
- `1` = HVAC_HEAT
- `2` = HVAC_MRNG_WRMUP
- `3` = HVAC_COOL
- `4` = HVAC_NIGHT_PURGE
- `5` = HVAC_PRE_COOL
- `6` = HVAC_OFF
- `7` = HVAC_TEST
- `8` = HVAC_EMERG_HEAT
- `9` = HVAC_FAN_ONLY
- `10` = HVAC_FREE_COOL
- `11` = HVAC_ICE
- `110` = HVAC_SLAVE_ACTIVE
- `111` = HVAC_LOW_FIRE
- `112` = HVAC_HIGH_FIRE
- `100` = HVAC_FLOW_TEMP
- `255` = HVAC_NUL

**Poll-List Eintrag:**

```python
("nviapplicmode_cfdm", 0xA382, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xA382;1;1;false
```

---

### Adresse `0xA383` (dezimal: 41859)

#### 1. nviSetpoint_CFDM [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA383` (41859 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Float (signed) |
| Skalierung | 0.01 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("nvisetpoint_cfdm", 0xA383, 2, 0.01, True),
```

**Telnet-Lesebefehl:**

```bash
read;0xA383;2;0.01;true
```

---

### Adresse `0xA38F` (dezimal: 41871)

#### 1. nvoPWRState_CFDM_state

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA38F` (41871 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'bool' |

**Mögliche Werte:**

- `0` = AUS
- `1` = EIN

**Poll-List Eintrag:**

```python
("nvopwrstate_cfdm_state_active", 0xA38F, 1, 'bool'),
```

**Telnet-Lesebefehl:**

```bash
read;0xA38F;1;'bool'
```

---

### Adresse `0xA391` (dezimal: 41873)

#### 1. nvoEffectSetpt_CFDM [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA391` (41873 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.01 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("nvoeffectsetpt_cfdm", 0xA391, 2, 0.01, True),
```

**Telnet-Lesebefehl:**

```bash
read;0xA391;2;0.01;true
```

---

### Adresse `0xA3C0` (dezimal: 41920)

#### 1. nviDHWC_Setpt [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA3C0` (41920 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Float (signed) |
| Skalierung | 0.01 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("nvidhwc_setpt", 0xA3C0, 2, 0.01, True),
```

**Telnet-Lesebefehl:**

```bash
read;0xA3C0;2;0.01;true
```

---

### Adresse `0xA3C2` (dezimal: 41922)

#### 1. nviDHWC_ApplicMode

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA3C2` (41922 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = HVAC_AUTO
- `1` = HVAC_HEAT
- `2` = HVAC_MRNG_WRMUP
- `3` = HVAC_COOL
- `4` = HVAC_NIGHT_PURGE
- `5` = HVAC_PRE_COOL
- `6` = HVAC_OFF
- `7` = HVAC_TEST
- `8` = HVAC_EMERG_HEAT
- `9` = HVAC_FAN_ONLY
- `10` = HVAC_FREE_COOL
- `11` = HVAC_ICE
- `255` = HVAC_NUL

**Poll-List Eintrag:**

```python
("nvidhwc_applicmode", 0xA3C2, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xA3C2;1;1;false
```

---

### Adresse `0xA3C5` (dezimal: 41925)

#### 1. nvoDHWC_EffSetpt [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA3C5` (41925 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.01 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("nvodhwc_effsetpt", 0xA3C5, 2, 0.01, True),
```

**Telnet-Lesebefehl:**

```bash
read;0xA3C5;2;0.01;true
```

---

### Adresse `0xA400` (dezimal: 41984)

#### 1. nviHCC1_ApplicMode

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA400` (41984 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = HVAC_AUTO
- `1` = HVAC_HEAT
- `2` = HVAC_MRNG_WRMUP
- `3` = HVAC_COOL
- `4` = HVAC_NIGHT_PURGE
- `5` = HVAC_PRE_COOL
- `6` = HVAC_OFF
- `7` = HVAC_TEST
- `8` = HVAC_EMERG_HEAT
- `9` = HVAC_FAN_ONLY
- `10` = HVAC_FREE_COOL
- `11` = HVAC_ICE
- `255` = HVAC_NUL
- `100` = HVAC_FLOW_TEMP
- `110` = HVAC_SLAVE_ACTIVE
- `111` = HVAC_LOW_FIRE
- `112` = HVAC_HIGH_FIRE
- `113` = HVAC_HEAT_DHW

**Poll-List Eintrag:**

```python
("nvihcc1_applicmode", 0xA400, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xA400;1;1;false
```

---

### Adresse `0xA401` (dezimal: 41985)

#### 1. nviHCC1_SpaceSetpt [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA401` (41985 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Float (signed) |
| Skalierung | 0.01 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("nvihcc1_spacesetpt", 0xA401, 2, 0.01, True),
```

**Telnet-Lesebefehl:**

```bash
read;0xA401;2;0.01;true
```

---

### Adresse `0xA403` (dezimal: 41987)

#### 1. nviHCC1_FlowSetpt [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA403` (41987 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Float (signed) |
| Skalierung | 0.01 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("nvihcc1_flowsetpt", 0xA403, 2, 0.01, True),
```

**Telnet-Lesebefehl:**

```bash
read;0xA403;2;0.01;true
```

---

### Adresse `0xA405` (dezimal: 41989)

#### 1. nvoHCC1_UnitState

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA405` (41989 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = HVAC_AUTO
- `1` = HVAC_HEAT
- `2` = HVAC_MRNG_WRMUP
- `3` = HVAC_COOL
- `4` = HVAC_NIGHT_PURGE
- `5` = HVAC_PRE_COOL
- `6` = HVAC_OFF
- `7` = HVAC_TEST
- `8` = HVAC_EMERG_HEAT
- `9` = HVAC_FAN_ONLY
- `10` = HVAC_FREE_COOL
- `11` = HVAC_ICE
- `255` = HVAC_NUL

**Poll-List Eintrag:**

```python
("nvohcc1_unitstate", 0xA405, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xA405;1;1;false
```

---

### Adresse `0xA406` (dezimal: 41990)

#### 1. nvoHCC1_EffRoomSetpt [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA406` (41990 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.01 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("nvohcc1_effroomsetpt", 0xA406, 2, 0.01, True),
```

**Telnet-Lesebefehl:**

```bash
read;0xA406;2;0.01;true
```

---

### Adresse `0xA440` (dezimal: 42048)

#### 1. nviHCC2_ApplicMode

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA440` (42048 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = HVAC_AUTO
- `1` = HVAC_HEAT
- `2` = HVAC_MRNG_WRMUP
- `3` = HVAC_COOL
- `4` = HVAC_NIGHT_PURGE
- `5` = HVAC_PRE_COOL
- `6` = HVAC_OFF
- `7` = HVAC_TEST
- `8` = HVAC_EMERG_HEAT
- `9` = HVAC_FAN_ONLY
- `10` = HVAC_FREE_COOL
- `11` = HVAC_ICE
- `255` = HVAC_NUL
- `113` = HVAC_HEAT_DHW
- `112` = HVAC_HIGH_FIRE
- `111` = HVAC_LOW_FIRE
- `110` = HVAC_SLAVE_ACTIVE

**Poll-List Eintrag:**

```python
("nvihcc2_applicmode", 0xA440, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xA440;1;1;false
```

---

### Adresse `0xA441` (dezimal: 42049)

#### 1. nviHCC2_SpaceSetpt [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA441` (42049 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Float (signed) |
| Skalierung | 0.01 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("nvihcc2_spacesetpt", 0xA441, 2, 0.01, True),
```

**Telnet-Lesebefehl:**

```bash
read;0xA441;2;0.01;true
```

---

### Adresse `0xA443` (dezimal: 42051)

#### 1. nviHCC2_FlowSetpt [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA443` (42051 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Float (signed) |
| Skalierung | 0.01 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("nvihcc2_flowsetpt", 0xA443, 2, 0.01, True),
```

**Telnet-Lesebefehl:**

```bash
read;0xA443;2;0.01;true
```

---

### Adresse `0xA445` (dezimal: 42053)

#### 1. nvoHCC2_UnitState

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA445` (42053 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = HVAC_AUTO
- `1` = HVAC_HEAT
- `2` = HVAC_MRNG_WRMUP
- `3` = HVAC_COOL
- `4` = HVAC_NIGHT_PURGE
- `5` = HVAC_PRE_COOL
- `6` = HVAC_OFF
- `7` = HVAC_TEST
- `8` = HVAC_EMERG_HEAT
- `9` = HVAC_FAN_ONLY
- `10` = HVAC_FREE_COOL
- `11` = HVAC_ICE
- `255` = HVAC_NUL

**Poll-List Eintrag:**

```python
("nvohcc2_unitstate", 0xA445, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xA445;1;1;false
```

---

### Adresse `0xA446` (dezimal: 42054)

#### 1. nvoHCC2_EffRoomSetpt [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA446` (42054 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.01 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("nvohcc2_effroomsetpt", 0xA446, 2, 0.01, True),
```

**Telnet-Lesebefehl:**

```bash
read;0xA446;2;0.01;true
```

---

### Adresse `0xA480` (dezimal: 42112)

#### 1. nviHCC3_ApplicMode

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA480` (42112 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = HVAC_AUTO
- `1` = HVAC_HEAT
- `2` = HVAC_MRNG_WRMUP
- `3` = HVAC_COOL
- `4` = HVAC_NIGHT_PURGE
- `5` = HVAC_PRE_COOL
- `6` = HVAC_OFF
- `7` = HVAC_TEST
- `8` = HVAC_EMERG_HEAT
- `9` = HVAC_FAN_ONLY
- `10` = HVAC_FREE_COOL
- `11` = HVAC_ICE
- `255` = HVAC_NUL
- `110` = HVAC_SLAVE_ACTIVE
- `111` = HVAC_LOW_FIRE
- `112` = HVAC_HIGH_FIRE
- `113` = HVAC_HEAT_DHW

**Poll-List Eintrag:**

```python
("nvihcc3_applicmode", 0xA480, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xA480;1;1;false
```

---

### Adresse `0xA481` (dezimal: 42113)

#### 1. nviHCC3_SpaceSetpt [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA481` (42113 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Float (signed) |
| Skalierung | 0.01 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("nvihcc3_spacesetpt", 0xA481, 2, 0.01, True),
```

**Telnet-Lesebefehl:**

```bash
read;0xA481;2;0.01;true
```

---

### Adresse `0xA483` (dezimal: 42115)

#### 1. nviHCC3_FlowSetpt [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA483` (42115 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R/W |
| Typ | Float (signed) |
| Skalierung | 0.01 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("nvihcc3_flowsetpt", 0xA483, 2, 0.01, True),
```

**Telnet-Lesebefehl:**

```bash
read;0xA483;2;0.01;true
```

---

### Adresse `0xA485` (dezimal: 42117)

#### 1. nvoHCC3_UnitState

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA485` (42117 dezimal) |
| Länge | 1 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Mögliche Werte:**

- `0` = HVAC_AUTO
- `1` = HVAC_HEAT
- `2` = HVAC_MRNG_WRMUP
- `3` = HVAC_COOL
- `4` = HVAC_NIGHT_PURGE
- `5` = HVAC_PRE_COOL
- `6` = HVAC_OFF
- `7` = HVAC_TEST
- `8` = HVAC_EMERG_HEAT
- `9` = HVAC_FAN_ONLY
- `10` = HVAC_FREE_COOL
- `11` = HVAC_ICE
- `255` = HVAC_NUL

**Poll-List Eintrag:**

```python
("nvohcc3_unitstate", 0xA485, 1, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xA485;1;1;false
```

---

### Adresse `0xA486` (dezimal: 42118)

#### 1. nvoHCC3_EffRoomSetpt [Grad C]

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xA486` (42118 dezimal) |
| Länge | 2 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Float (signed) |
| Skalierung | 0.01 |
| Einheit | Grad C |

**Poll-List Eintrag:**

```python
("nvohcc3_effroomsetpt", 0xA486, 2, 0.01, True),
```

**Telnet-Lesebefehl:**

```bash
read;0xA486;2;0.01;true
```

---

### Adresse `0xC015` (dezimal: 49173)

#### 1. GWG_KM_Sachnr_DAP1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xC015` (49173 dezimal) |
| Länge | 7 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("system_sachnr_dap1", 0xC015, 7, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xC015;7;'raw'
```

---

### Adresse `0xC023` (dezimal: 49187)

#### 1. GWG_KM_Sachnr_Mischer_HK2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xC023` (49187 dezimal) |
| Länge | 7 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("system_sachnr_mixer_hk2", 0xC023, 7, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xC023;7;'raw'
```

---

### Adresse `0xC02A` (dezimal: 49194)

#### 1. GWG_KM_Sachnr_Mischer_HK3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xC02A` (49194 dezimal) |
| Länge | 7 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("system_sachnr_mixer_hk3", 0xC02A, 7, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xC02A;7;'raw'
```

---

### Adresse `0xC130` (dezimal: 49456)

#### 1. GWG_KM_Zusatzdaten_DAP1

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xC130` (49456 dezimal) |
| Länge | 16 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("system_zusatzdaten_dap1", 0xC130, 16, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xC130;16;1;false
```

---

### Adresse `0xC140` (dezimal: 49472)

#### 1. GWG_KM_Zusatzdaten_DAP2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xC140` (49472 dezimal) |
| Länge | 16 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("system_zusatzdaten_dap2", 0xC140, 16, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xC140;16;1;false
```

---

### Adresse `0xC150` (dezimal: 49488)

#### 1. GWG_KM_Zusatzdaten_Mischer_HK2

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xC150` (49488 dezimal) |
| Länge | 16 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("system_zusatzdaten_mixer_hk2", 0xC150, 16, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xC150;16;1;false
```

---

### Adresse `0xC160` (dezimal: 49504)

#### 1. GWG_KM_Zusatzdaten_Mischer_HK3

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xC160` (49504 dezimal) |
| Länge | 16 Byte(s) |
| Lesen/Schreiben | R |
| Typ | Integer |
| Skalierung | 1 |

**Poll-List Eintrag:**

```python
("system_zusatzdaten_mixer_hk3", 0xC160, 16, 1, False),
```

**Telnet-Lesebefehl:**

```bash
read;0xC160;16;1;false
```

---

### Adresse `0xF000` (dezimal: 61440)

#### 1. HWHerstellNrRegelung

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xF000` (61440 dezimal) |
| Länge | 16 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("hwherstellnrregelung", 0xF000, 16, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xF000;16;'raw'
```

---

### Adresse `0xF010` (dezimal: 61456)

#### 1. HWHerstellNrKessel

| Eigenschaft | Wert |
|-------------|------|
| Adresse | `0xF010` (61456 dezimal) |
| Länge | 16 Byte(s) |
| Lesen/Schreiben | R |
| Typ | 'raw' |

**Poll-List Eintrag:**

```python
("hwherstellnrkessel", 0xF010, 16, 'raw'),
```

**Telnet-Lesebefehl:**

```bash
read;0xF010;16;'raw'
```

---

