#!/usr/bin/env python3
"""
Test script to verify Viessmann addresses via telnet
Usage: python3 test_addresses.py <host> <port> [category]
Example: python3 test_addresses.py BoekArc 65234 Temperaturen
"""

import socket
import time
import sys
import json

# Address test data
TEST_DATA = {
    "System und Identifikation": [
        {
            "name": "SystemIdent_SX",
            "address": "0x00F8",
            "command": "read;0x00F8;1;1;false"
        },
        {
            "name": "GWGReglerkennung2010",
            "address": "0x00F9",
            "command": "read;0x00F9;1;'raw'"
        },
        {
            "name": "GWG_Kennung",
            "address": "0x00F9",
            "command": "read;0x00F9;1;'raw'"
        },
        {
            "name": "GWGReglerkennung",
            "address": "0x00F9",
            "command": "read;0x00F9;1;'raw'"
        },
        {
            "name": "Uhrzeit",
            "address": "0x088E",
            "command": "read;0x088E;8;'vdatetime'"
        },
        {
            "name": "Umschaltventil",
            "address": "0x0A10",
            "command": "read;0x0A10;1;'raw'"
        },
        {
            "name": "K2E_KonfiKennungAnschluss",
            "address": "0x572E",
            "command": "read;0x572E;1;'raw'"
        },
        {
            "name": "K2E_KonfiKennungAnschlussD",
            "address": "0x572E",
            "command": "read;0x572E;1;'raw'"
        },
        {
            "name": "GFA_Kennung",
            "address": "0x7650",
            "command": "read;0x7650;1;'raw'"
        },
        {
            "name": "KS_Karte_GWG_Kennung",
            "address": "0x7656",
            "command": "read;0x7656;1;1;false"
        },
        {
            "name": "K2D_KonfiKennungSTRS1",
            "address": "0x772D",
            "command": "read;0x772D;1;'raw'"
        },
        {
            "name": "K95_KennungDekatelM",
            "address": "0x7795",
            "command": "read;0x7795;1;'raw'"
        },
        {
            "name": "K95_KennungVitocom100",
            "address": "0x7795",
            "command": "read;0x7795;1;'raw'"
        },
    ],
    "Temperaturen": [
        {
            "name": "Temperatur_Hydraulische_Weiche",
            "address": "0x080C",
            "command": "read;0x080C;2;0.1;true"
        },
        {
            "name": "TiefpassTemperaturwert_KTS_A1",
            "address": "0x0810",
            "command": "read;0x0810;2;0.1;true"
        },
        {
            "name": "TiefpassTemperaturwert_KTS",
            "address": "0x0810",
            "command": "read;0x0810;2;0.1;true"
        },
        {
            "name": "TiefpassTemperaturwertWW1",
            "address": "0x0812",
            "command": "read;0x0812;2;0.1;true"
        },
        {
            "name": "TiefpassTemperaturwerWW2",
            "address": "0x0814",
            "command": "read;0x0814;2;0.1;true"
        },
        {
            "name": "TiefpassTemperaturwert_AGTS",
            "address": "0x0816",
            "command": "read;0x0816;2;0.1;true"
        },
        {
            "name": "TiefpassTemperaturwert_VTS",
            "address": "0x081A",
            "command": "read;0x081A;2;0.1;true"
        },
        {
            "name": "TemperaturFehler_ATS_GWG",
            "address": "0x083A",
            "command": "read;0x083A;1;'raw'"
        },
        {
            "name": "TemperaturFehler_KTS_GWG",
            "address": "0x083B",
            "command": "read;0x083B;1;'raw'"
        },
        {
            "name": "TemperaturFehler_STS1_GWG",
            "address": "0x083C",
            "command": "read;0x083C;1;'raw'"
        },
        {
            "name": "TemperaturFehler_STS2",
            "address": "0x083D",
            "command": "read;0x083D;1;'raw'"
        },
        {
            "name": "TemperaturFehler_AGTS",
            "address": "0x083E",
            "command": "read;0x083E;1;'raw'"
        },
        {
            "name": "TemperaturFehler_VLTS_GWG",
            "address": "0x0840",
            "command": "read;0x0840;1;'raw'"
        },
        {
            "name": "TiefpassTemperatur_RTS_A1M1",
            "address": "0x0896",
            "command": "read;0x0896;2;0.1;true"
        },
        {
            "name": "TiefpassTemperaturwert_RTS_M2",
            "address": "0x0898",
            "command": "read;0x0898;2;0.1;true"
        },
        {
            "name": "TiefpassTemperaturwert_RTS_M3",
            "address": "0x089A",
            "command": "read;0x089A;2;0.1;true"
        },
        {
            "name": "HO2B_SensorStatus_RTS_M1",
            "address": "0x089C",
            "command": "read;0x089C;1;'raw'"
        },
        {
            "name": "HO2B_SensorStatus_RTS_M2",
            "address": "0x089D",
            "command": "read;0x089D;1;'raw'"
        },
        {
            "name": "HO2B_SensorStatus_RTS_M3",
            "address": "0x089E",
            "command": "read;0x089E;1;'raw'"
        },
        {
            "name": "BedienRTSolltemperaturA1M1",
            "address": "0x2306",
            "command": "read;0x2306;1;1;false"
        },
        {
            "name": "BedienRTSolltemperaturReduziertA1M1",
            "address": "0x2307",
            "command": "read;0x2307;1;1;false"
        },
        {
            "name": "BedienRTSoll_PartyA1M1",
            "address": "0x2308",
            "command": "read;0x2308;1;1;false"
        },
        {
            "name": "ExternRTSolltemperaturA1M1",
            "address": "0x2321",
            "command": "read;0x2321;1;1;false"
        },
        {
            "name": "KF1_KonfiTemperaturprogrammM1",
            "address": "0x27F1",
            "command": "read;0x27F1;1;'raw'"
        },
        {
            "name": "KFA_KonfiUeberhoehungVTSollA1",
            "address": "0x27FA",
            "command": "read;0x27FA;1;1;false"
        },
        {
            "name": "KFB_KonfiDauerUeberhoehungVTSollA1_GWG2010",
            "address": "0x27FB",
            "command": "read;0x27FB;1;2;false"
        },
        {
            "name": "BedienRTSolltemperaturM2",
            "address": "0x3306",
            "command": "read;0x3306;1;1;false"
        },
        {
            "name": "BedienRTSolltemperaturReduziertM2",
            "address": "0x3307",
            "command": "read;0x3307;1;1;false"
        },
        {
            "name": "BedienRTSoll_PartyM2",
            "address": "0x3308",
            "command": "read;0x3308;1;1;false"
        },
        {
            "name": "ExternRTSolltemperaturM2",
            "address": "0x3321",
            "command": "read;0x3321;1;1;false"
        },
        {
            "name": "KF1_KonfiTemperaturprogrammM2",
            "address": "0x37F1",
            "command": "read;0x37F1;1;'raw'"
        },
        {
            "name": "KFA_KonfiUeberhoehungVTSollM2",
            "address": "0x37FA",
            "command": "read;0x37FA;1;1;false"
        },
        {
            "name": "KFB_KonfiDauerUeberhoehungVTSollM2_GWG2010",
            "address": "0x37FB",
            "command": "read;0x37FB;1;2;false"
        },
        {
            "name": "BedienRTSolltemperaturM3",
            "address": "0x4306",
            "command": "read;0x4306;1;1;false"
        },
        {
            "name": "BedienRTSolltemperaturReduziertM3",
            "address": "0x4307",
            "command": "read;0x4307;1;1;false"
        },
        {
            "name": "BedienRTSoll_PartyM3",
            "address": "0x4308",
            "command": "read;0x4308;1;1;false"
        },
        {
            "name": "ExternRTSolltemperaturM3",
            "address": "0x4321",
            "command": "read;0x4321;1;1;false"
        },
        {
            "name": "KF1_KonfiTemperaturprogrammM3",
            "address": "0x47F1",
            "command": "read;0x47F1;1;'raw'"
        },
        {
            "name": "KFA_KonfiUeberhoehungVTSollM3",
            "address": "0x47FA",
            "command": "read;0x47FA;1;1;false"
        },
        {
            "name": "KFB_KonfiDauerUeberhoehungVTSollM3_GWG2010",
            "address": "0x47FB",
            "command": "read;0x47FB;1;2;false"
        },
        {
            "name": "TiefpassTemperaturwert_ATS",
            "address": "0x5525",
            "command": "read;0x5525;2;0.1;true"
        },
        {
            "name": "nvoOATemp",
            "address": "0xA14F",
            "command": "read;0xA14F;2;0.01;true"
        },
        {
            "name": "nvoSupplyTemp_CFDM",
            "address": "0xA393",
            "command": "read;0xA393;2;0.01;true"
        },
        {
            "name": "nvoDHWC_ActTemp",
            "address": "0xA3C3",
            "command": "read;0xA3C3;2;0.01;true"
        },
    ],
    "Heizkreis 1 (M1)": [
        {
            "name": "BedienSparbetriebA1M1",
            "address": "0x2302",
            "command": "read;0x2302;1;'raw'"
        },
        {
            "name": "BedienPartybetriebA1M1",
            "address": "0x2303",
            "command": "read;0x2303;1;'raw'"
        },
        {
            "name": "FerienBeginnA1M1",
            "address": "0x2309",
            "command": "read;0x2309;8;'vdatetime'"
        },
        {
            "name": "FerienEndeA1M1",
            "address": "0x2311",
            "command": "read;0x2311;8;'vdatetime'"
        },
        {
            "name": "BedienteilBA_GWGA1",
            "address": "0x2323",
            "command": "read;0x2323;1;'raw'"
        },
        {
            "name": "NRx_PartybetriebA1M1_D",
            "address": "0x2330",
            "command": "read;0x2330;1;'raw'"
        },
        {
            "name": "NRx_SparbetriebA1M1_D",
            "address": "0x2331",
            "command": "read;0x2331;1;'raw'"
        },
        {
            "name": "HK_AktuelleBetriebsartA1M1",
            "address": "0x2500",
            "command": "read;0x2500;1;'raw'"
        },
        {
            "name": "HK_Frostgefahr_aktivA1M1",
            "address": "0x2500",
            "command": "read;0x2500;1;'raw'"
        },
        {
            "name": "HK_RaumsolltemperaturaktuellA1M1",
            "address": "0x2500",
            "command": "read;0x2500;2;0.1;true"
        },
        {
            "name": "HK1_Kennung",
            "address": "0x2520",
            "command": "read;0x2520;1;'raw'"
        },
        {
            "name": "HK_ReglervarianteA1M1",
            "address": "0x2521",
            "command": "read;0x2521;1;'raw'"
        },
        {
            "name": "HK_FerienbetriebA1M1",
            "address": "0x2535",
            "command": "read;0x2535;1;'raw'"
        },
        {
            "name": "VT_SolltemperaturA1M1",
            "address": "0x2544",
            "command": "read;0x2544;2;0.1;true"
        },
        {
            "name": "ExtBetriebsartenumschaltung_A1M1",
            "address": "0x2549",
            "command": "read;0x2549;1;'raw'"
        },
        {
            "name": "KA0_KennungFernbedienungA1M1",
            "address": "0x27A0",
            "command": "read;0x27A0;1;'raw'"
        },
        {
            "name": "KA0_KonfiKennungFBA1M1",
            "address": "0x27A0",
            "command": "read;0x27A0;1;'raw'"
        },
        {
            "name": "KA1_GWG_Sperren_FB_HK1",
            "address": "0x27A1",
            "command": "read;0x27A1;1;'raw'"
        },
        {
            "name": "KA2_KonfiSpeichervorrangA1M1",
            "address": "0x27A2",
            "command": "read;0x27A2;1;'raw'"
        },
        {
            "name": "KA3_KonfiFrostgrenzeA1M1_GWG_4",
            "address": "0x27A3",
            "command": "read;0x27A3;1;0.1;true"
        },
        {
            "name": "KA4_KonfiKeineFrostschutzfunktionA1M1",
            "address": "0x27A4",
            "command": "read;0x27A4;1;'raw'"
        },
        {
            "name": "KA5_KonfSommersparSchaltschwelleA1M1",
            "address": "0x27A5",
            "command": "read;0x27A5;1;'raw'"
        },
        {
            "name": "KA6_KonfiAbsolutSommersparA1M1",
            "address": "0x27A6",
            "command": "read;0x27A6;1;1;false"
        },
        {
            "name": "KA7_KonfiMischersparfunktionM1",
            "address": "0x27A7",
            "command": "read;0x27A7;1;'raw'"
        },
        {
            "name": "KA9_KonfiHKpumpeBeiReduziertA1M1",
            "address": "0x27A9",
            "command": "read;0x27A9;1;1;false"
        },
        {
            "name": "KB0_KonfiRaumaufschaltungA1M1",
            "address": "0x27B0",
            "command": "read;0x27B0;1;'raw'"
        },
        {
            "name": "KB2_KonfiRaumeinflussA1M1",
            "address": "0x27B2",
            "command": "read;0x27B2;1;1;false"
        },
        {
            "name": "KB5_KonfiRaumSommerspar_GWGA1M1",
            "address": "0x27B5",
            "command": "read;0x27B5;1;1;false"
        },
        {
            "name": "KC5_KonfiMinimalbegrenzungA1M1",
            "address": "0x27C5",
            "command": "read;0x27C5;1;1;false"
        },
        {
            "name": "KC6_KonfiMaxbegrenzung_VT_SollwertA1M1",
            "address": "0x27C6",
            "command": "read;0x27C6;1;1;false"
        },
        {
            "name": "KD3_KonfiNeigungA1",
            "address": "0x27D3",
            "command": "read;0x27D3;1;0.1;true"
        },
        {
            "name": "KD3_KonfiNeigungA1D",
            "address": "0x27D3",
            "command": "read;0x27D3;1;0.1;true"
        },
        {
            "name": "KD4_KonfiNiveauA1",
            "address": "0x27D4",
            "command": "read;0x27D4;1;0.1;true"
        },
        {
            "name": "KD4_KonfiNiveauA1D",
            "address": "0x27D4",
            "command": "read;0x27D4;1;0.1;true"
        },
        {
            "name": "KD5_KonfiWirkungExtBA_UmschaltungA1M1",
            "address": "0x27D5",
            "command": "read;0x27D5;1;'raw'"
        },
        {
            "name": "KD5_WirkungExtBA_UmschaltungA1M1",
            "address": "0x27D5",
            "command": "read;0x27D5;1;'raw'"
        },
        {
            "name": "KD6_GWG_HKP1_Funktion_ExtSperren",
            "address": "0x27D6",
            "command": "read;0x27D6;1;'raw'"
        },
        {
            "name": "KD7_GWG_HKP1_Funktion_ExtAnforderung",
            "address": "27D7",
            "command": "read;27D7;1;'raw'"
        },
        {
            "name": "KD8_GWG_HK1_Zuordnung_BA_auf_DigEingang",
            "address": "0x27D8",
            "command": "read;0x27D8;1;'raw'"
        },
        {
            "name": "KE1_KonfiOffsetRT_SolltemperaturA1M1",
            "address": "0x27E1",
            "command": "read;0x27E1;1;'raw'"
        },
        {
            "name": "KE2_KonfiRT_KorrekturFernbedienungA1M1",
            "address": "0x27E2",
            "command": "read;0x27E2;1;1;false"
        },
        {
            "name": "KE5_KonfiKennung_D_PumpeA1_GWG",
            "address": "0x27E5",
            "command": "read;0x27E5;1;'raw'"
        },
        {
            "name": "KE5_KonfiKennung_D_PumpeA1M1_KM",
            "address": "0x27E5",
            "command": "read;0x27E5;1;'raw'"
        },
        {
            "name": "KE6_KonfiMaxDrehzahlA1M1_GWG",
            "address": "0x27E6",
            "command": "read;0x27E6;1;1;false"
        },
        {
            "name": "KE7_KonfiMinDrehzahlA1M1_GWG",
            "address": "0x27E7",
            "command": "read;0x27E7;1;1;false"
        },
        {
            "name": "KE8_KonfiNebenbetriebA1M1_GWG",
            "address": "0x27E8",
            "command": "read;0x27E8;1;'raw'"
        },
        {
            "name": "KE9_KonfiDrehzahlReduziertA1M1_GWG",
            "address": "0x27E9",
            "command": "read;0x27E9;1;1;false"
        },
        {
            "name": "KF2_KonfiPartyzeitGWGA1",
            "address": "0x27F2",
            "command": "read;0x27F2;1;1;false"
        },
        {
            "name": "KF8_KonfiStartModTRSollredA1",
            "address": "0x27F8",
            "command": "read;0x27F8;1;0.1;true"
        },
        {
            "name": "KF9_KonfiEndeModTRSollredA1",
            "address": "0x27F9",
            "command": "read;0x27F9;1;0.1;true"
        },
        {
            "name": "VorlauftemperaturM1",
            "address": "0x2900",
            "command": "read;0x2900;2;0.1;true"
        },
        {
            "name": "VorlauftemperaturstatusA1M1",
            "address": "0x2904",
            "command": "read;0x2904;1;'raw'"
        },
        {
            "name": "HK_PumpenzustandA1M1",
            "address": "0x2906",
            "command": "read;0x2906;1;'raw'"
        },
    ],
    "Heizkreis 2 (M2)": [
        {
            "name": "BedienSparbetriebM2",
            "address": "0x3302",
            "command": "read;0x3302;1;'raw'"
        },
        {
            "name": "BedienPartybetriebM2",
            "address": "0x3303",
            "command": "read;0x3303;1;'raw'"
        },
        {
            "name": "FerienBeginnM2",
            "address": "0x3309",
            "command": "read;0x3309;8;'vdatetime'"
        },
        {
            "name": "FerienEndeM2",
            "address": "0x3311",
            "command": "read;0x3311;8;'vdatetime'"
        },
        {
            "name": "BedienteilBA_GWGM2",
            "address": "0x3323",
            "command": "read;0x3323;1;'raw'"
        },
        {
            "name": "NRx_PartybetriebM2_D",
            "address": "0x3330",
            "command": "read;0x3330;1;'raw'"
        },
        {
            "name": "NRx_SparbetriebM2_D",
            "address": "0x3331",
            "command": "read;0x3331;1;'raw'"
        },
        {
            "name": "HK_AktuelleBetriebsartM2",
            "address": "0x3500",
            "command": "read;0x3500;1;'raw'"
        },
        {
            "name": "HK_Frostgefahr_aktivM2",
            "address": "0x3500",
            "command": "read;0x3500;1;'raw'"
        },
        {
            "name": "HK_RaumsolltemperaturaktuellM2",
            "address": "0x3500",
            "command": "read;0x3500;2;0.1;true"
        },
        {
            "name": "HK_ReglervarianteM2",
            "address": "0x3521",
            "command": "read;0x3521;1;'raw'"
        },
        {
            "name": "HK_FerienbetriebM2",
            "address": "0x3535",
            "command": "read;0x3535;1;'raw'"
        },
        {
            "name": "VT_SolltemperaturM2",
            "address": "0x3544",
            "command": "read;0x3544;2;0.1;true"
        },
        {
            "name": "ExtBetriebsartenumschaltung_M2",
            "address": "0x3549",
            "command": "read;0x3549;1;'raw'"
        },
        {
            "name": "KA0_FernbedienungM2",
            "address": "0x37A0",
            "command": "read;0x37A0;1;'raw'"
        },
        {
            "name": "KA0_KonfiKennungFBM2",
            "address": "0x37A0",
            "command": "read;0x37A0;1;'raw'"
        },
        {
            "name": "KA0_KonfiKennungFernbedienungM2",
            "address": "0x37A0",
            "command": "read;0x37A0;1;'raw'"
        },
        {
            "name": "KA1_GWG_Sperren_FB_HK2",
            "address": "0x37A1",
            "command": "read;0x37A1;1;'raw'"
        },
        {
            "name": "KA2_KonfiSpeichervorrangM2",
            "address": "0x37A2",
            "command": "read;0x37A2;1;'raw'"
        },
        {
            "name": "KA3_KonfiFrostgrenzeM2_GWG_4",
            "address": "0x37A3",
            "command": "read;0x37A3;1;0.1;true"
        },
        {
            "name": "KA4_KonfiKeineFrostschutzfunktionM2",
            "address": "0x37A4",
            "command": "read;0x37A4;1;'raw'"
        },
        {
            "name": "KA5_KonfSommersparSchaltschwelleM2",
            "address": "0x37A5",
            "command": "read;0x37A5;1;'raw'"
        },
        {
            "name": "KA6_KonfiAbsolutSommersparM2",
            "address": "0x37A6",
            "command": "read;0x37A6;1;1;false"
        },
        {
            "name": "KA7_KonfiMischersparfunktionM2",
            "address": "0x37A7",
            "command": "read;0x37A7;1;'raw'"
        },
        {
            "name": "KA8_KonfiWirkung_aufPumpe",
            "address": "0x37A8",
            "command": "read;0x37A8;1;'raw'"
        },
        {
            "name": "KA9_KonfiHKpumpeBeiReduziertM2",
            "address": "0x37A9",
            "command": "read;0x37A9;1;1;false"
        },
        {
            "name": "KB0_KonfiRaumaufschaltungM2",
            "address": "0x37B0",
            "command": "read;0x37B0;1;'raw'"
        },
        {
            "name": "KB2_KonfiRaumeinflussM2",
            "address": "0x37B2",
            "command": "read;0x37B2;1;1;false"
        },
        {
            "name": "KB5_KonfiRaumSommerspar_GWGM2",
            "address": "0x37B5",
            "command": "read;0x37B5;1;1;false"
        },
        {
            "name": "KC5_KonfiMinimalbegrenzungM2",
            "address": "0x37C5",
            "command": "read;0x37C5;1;1;false"
        },
        {
            "name": "KC6_KonfiMaxbegrenzung_VT_SollwertM2",
            "address": "0x37C6",
            "command": "read;0x37C6;1;1;false"
        },
        {
            "name": "KD3_KonfiNeigungM2",
            "address": "0x37D3",
            "command": "read;0x37D3;1;0.1;true"
        },
        {
            "name": "KD3_KonfiNeigungM2D",
            "address": "0x37D3",
            "command": "read;0x37D3;1;0.1;true"
        },
        {
            "name": "KD4_KonfiNiveauM2",
            "address": "0x37D4",
            "command": "read;0x37D4;1;0.1;true"
        },
        {
            "name": "KD4_KonfiNiveauM2D",
            "address": "0x37D4",
            "command": "read;0x37D4;1;0.1;true"
        },
        {
            "name": "KD5_KonfiWirkungExtBA_UmschaltungM2",
            "address": "0x37D5",
            "command": "read;0x37D5;1;'raw'"
        },
        {
            "name": "KD5_WirkungExtBA_UmschaltungM2",
            "address": "0x37D5",
            "command": "read;0x37D5;1;'raw'"
        },
        {
            "name": "KD6_GWG_HKP2_Funktion_ExtSperren",
            "address": "0x37D6",
            "command": "read;0x37D6;1;'raw'"
        },
        {
            "name": "KD7_GWG_HKP2_Funktion_ExtAnforderung",
            "address": "37D7",
            "command": "read;37D7;1;'raw'"
        },
        {
            "name": "KD8_GWG_HK2_Zuordnung_BA_auf_DigEingang",
            "address": "0x37D8",
            "command": "read;0x37D8;1;'raw'"
        },
        {
            "name": "KE1_KonfiOffsetRT_SolltemperaturM2",
            "address": "0x37E1",
            "command": "read;0x37E1;1;'raw'"
        },
        {
            "name": "KE2_KonfiRT_KorrekturFernbedienungM2",
            "address": "0x37E2",
            "command": "read;0x37E2;1;1;false"
        },
        {
            "name": "KE5_KonfiKennung_D_PumpeM2_GWG",
            "address": "0x37E5",
            "command": "read;0x37E5;1;'raw'"
        },
        {
            "name": "KE5_KonfiKennung_D_PumpeM2KM",
            "address": "0x37E5",
            "command": "read;0x37E5;1;'raw'"
        },
        {
            "name": "KE6_KonfiMaxDrehzahlM2_GWG",
            "address": "0x37E6",
            "command": "read;0x37E6;1;1;false"
        },
        {
            "name": "KE7_KonfiMinDrehzahlM2_GWG",
            "address": "0x37E7",
            "command": "read;0x37E7;1;1;false"
        },
        {
            "name": "KE8_KonfiNebenbetriebM2_GWG",
            "address": "0x37E8",
            "command": "read;0x37E8;1;'raw'"
        },
        {
            "name": "KE9_KonfiDrehzahlReduziertM2_GWG",
            "address": "0x37E9",
            "command": "read;0x37E9;1;1;false"
        },
        {
            "name": "KF2_KonfiPartyzeitGWGM2",
            "address": "0x37F2",
            "command": "read;0x37F2;1;1;false"
        },
        {
            "name": "KF8_KonfiStartModTRSollredM2",
            "address": "0x37F8",
            "command": "read;0x37F8;1;0.1;true"
        },
        {
            "name": "KF9_KonfiEndeModTRSollredM2",
            "address": "0x37F9",
            "command": "read;0x37F9;1;0.1;true"
        },
        {
            "name": "VorlauftemperaturM2",
            "address": "0x3900",
            "command": "read;0x3900;2;0.1;true"
        },
        {
            "name": "Status_2_M2",
            "address": "0x3904",
            "command": "read;0x3904;1;'raw'"
        },
        {
            "name": "HK_PumpenzustandM2",
            "address": "0x3906",
            "command": "read;0x3906;1;'raw'"
        },
    ],
    "Heizkreis 3 (M3)": [
        {
            "name": "0x4009",
            "address": "0x4009",
            "command": "read;0x4009;1;1;false"
        },
        {
            "name": "0x401A",
            "address": "0x401A",
            "command": "read;0x401A;1;1;false"
        },
        {
            "name": "0x401C",
            "address": "0x401C",
            "command": "read;0x401C;1;1;false"
        },
        {
            "name": "0x401D",
            "address": "0x401D",
            "command": "read;0x401D;1;1;false"
        },
        {
            "name": "BedienSparbetriebM3",
            "address": "0x4302",
            "command": "read;0x4302;1;'raw'"
        },
        {
            "name": "BedienPartybetriebM3",
            "address": "0x4303",
            "command": "read;0x4303;1;'raw'"
        },
        {
            "name": "FerienBeginnM3",
            "address": "0x4309",
            "command": "read;0x4309;8;'vdatetime'"
        },
        {
            "name": "FerienEndeM3",
            "address": "0x4311",
            "command": "read;0x4311;8;'vdatetime'"
        },
        {
            "name": "BedienteilBA_GWGM3",
            "address": "4323",
            "command": "read;4323;1;'raw'"
        },
        {
            "name": "NRx_PartybetriebM3_D",
            "address": "0x4330",
            "command": "read;0x4330;1;'raw'"
        },
        {
            "name": "NRx_SparbetriebM3_D",
            "address": "0x4331",
            "command": "read;0x4331;1;'raw'"
        },
        {
            "name": "HK_AktuelleBetriebsartM3",
            "address": "0x4500",
            "command": "read;0x4500;1;'raw'"
        },
        {
            "name": "HK_Frostgefahr_aktivM3",
            "address": "0x4500",
            "command": "read;0x4500;1;'raw'"
        },
        {
            "name": "HK_RaumsolltemperaturaktuellM3",
            "address": "0x4500",
            "command": "read;0x4500;2;0.1;true"
        },
        {
            "name": "HK_ReglervarianteM3",
            "address": "0x4521",
            "command": "read;0x4521;1;'raw'"
        },
        {
            "name": "HK_FerienbetriebM3",
            "address": "0x4535",
            "command": "read;0x4535;1;'raw'"
        },
        {
            "name": "VT_SolltemperaturM3",
            "address": "0x4544",
            "command": "read;0x4544;2;0.1;true"
        },
        {
            "name": "ExtBetriebsartenumschaltung_M3",
            "address": "0x4549",
            "command": "read;0x4549;1;'raw'"
        },
        {
            "name": "KA0_FernbedienungM3",
            "address": "0x47A0",
            "command": "read;0x47A0;1;'raw'"
        },
        {
            "name": "KA0_KonfiKennungFBM3",
            "address": "0x47A0",
            "command": "read;0x47A0;1;'raw'"
        },
        {
            "name": "KA0_KonfiKennungFernbedienungM3",
            "address": "0x47A0",
            "command": "read;0x47A0;1;'raw'"
        },
        {
            "name": "KA1_GWG_Sperren_FB_HK3",
            "address": "0x47A1",
            "command": "read;0x47A1;1;'raw'"
        },
        {
            "name": "KA2_KonfiSpeichervorrangM3",
            "address": "0x47A2",
            "command": "read;0x47A2;1;'raw'"
        },
        {
            "name": "KA3_KonfiFrostgrenzeM3",
            "address": "0x47A3",
            "command": "read;0x47A3;1;0.1;true"
        },
        {
            "name": "KA4_KonfiKeineFrostschutzfunktionM3",
            "address": "0x47A4",
            "command": "read;0x47A4;1;'raw'"
        },
        {
            "name": "KA5_KonfSommersparSchaltschwelleM3",
            "address": "0x47A5",
            "command": "read;0x47A5;1;'raw'"
        },
        {
            "name": "KA6_KonfiAbsolutSommersparM3",
            "address": "0x47A6",
            "command": "read;0x47A6;1;1;false"
        },
        {
            "name": "KA7_KonfiMischersparfunktionM3",
            "address": "0x47A7",
            "command": "read;0x47A7;1;'raw'"
        },
        {
            "name": "KA8_KonfiWirkung_aufPumpe",
            "address": "0x47A8",
            "command": "read;0x47A8;1;'raw'"
        },
        {
            "name": "KA9_KonfiHKpumpeBeiReduziertM3",
            "address": "0x47A9",
            "command": "read;0x47A9;1;1;false"
        },
        {
            "name": "KB0_KonfiRaumaufschaltungM3",
            "address": "0x47B0",
            "command": "read;0x47B0;1;'raw'"
        },
        {
            "name": "KB2_KonfiRaumeinflussM3",
            "address": "0x47B2",
            "command": "read;0x47B2;1;1;false"
        },
        {
            "name": "KB5_KonfiRaumSommerspar_GWGM3",
            "address": "0x47B5",
            "command": "read;0x47B5;1;1;false"
        },
        {
            "name": "KC5_KonfiMinimalbegrenzungM3",
            "address": "0x47C5",
            "command": "read;0x47C5;1;1;false"
        },
        {
            "name": "KC6_KonfiMaxbegrenzung_VT_SollwertM3",
            "address": "0x47C6",
            "command": "read;0x47C6;1;1;false"
        },
        {
            "name": "KC6_KonfiMaximalbegrenzung_VT_SollwertM3",
            "address": "0x47C6",
            "command": "read;0x47C6;1;1;false"
        },
        {
            "name": "KD3_KonfiNeigungM3",
            "address": "0x47D3",
            "command": "read;0x47D3;1;0.1;true"
        },
        {
            "name": "KD3_KonfiNeigungM3D",
            "address": "0x47D3",
            "command": "read;0x47D3;1;0.1;true"
        },
        {
            "name": "KD4_KonfiNiveauM3",
            "address": "0x47D4",
            "command": "read;0x47D4;1;0.1;true"
        },
        {
            "name": "KD4_KonfiNiveauM3D",
            "address": "0x47D4",
            "command": "read;0x47D4;1;0.1;true"
        },
        {
            "name": "KD5_KonfiWirkungExtBA_UmschaltungM3",
            "address": "0x47D5",
            "command": "read;0x47D5;1;'raw'"
        },
        {
            "name": "KD5_WirkungExtBA_UmschaltungM3",
            "address": "0x47D5",
            "command": "read;0x47D5;1;'raw'"
        },
        {
            "name": "KD6_GWG_HKP3_Funktion_ExtSperren",
            "address": "0x47D6",
            "command": "read;0x47D6;1;'raw'"
        },
        {
            "name": "KD7_GWG_HKP3_Funktion_ExtAnforderung",
            "address": "0x47D7",
            "command": "read;0x47D7;1;'raw'"
        },
        {
            "name": "KD8_GWG_HK3_Zuordnung_BA_auf_DigEingang",
            "address": "0x47D8",
            "command": "read;0x47D8;1;'raw'"
        },
        {
            "name": "KE1_KonfiOffsetRT_SolltemperaturM3",
            "address": "0x47E1",
            "command": "read;0x47E1;1;'raw'"
        },
        {
            "name": "KE2_KonfiRT_KorrekturFernbedienungM3",
            "address": "0x47E2",
            "command": "read;0x47E2;1;1;false"
        },
        {
            "name": "KE5_KonfiKennung_D_PumpeM3_GWG",
            "address": "0x47E5",
            "command": "read;0x47E5;1;'raw'"
        },
        {
            "name": "KE5_KonfiKennung_D_PumpeM3",
            "address": "0x47E5",
            "command": "read;0x47E5;1;'raw'"
        },
        {
            "name": "KE5_KonfiKennung_D_PumpeM3KM",
            "address": "0x47E5",
            "command": "read;0x47E5;1;'raw'"
        },
        {
            "name": "KE6_KonfiMaxDrehzahlM3_GWG",
            "address": "0x47E6",
            "command": "read;0x47E6;1;1;false"
        },
        {
            "name": "KE6_KonfiDPumpeMaxDrehzahlM3",
            "address": "0x47E6",
            "command": "read;0x47E6;1;1;false"
        },
        {
            "name": "KE7_KonfiDPumpeMinDrehzahlM3",
            "address": "0x47E7",
            "command": "read;0x47E7;1;1;false"
        },
        {
            "name": "KE7_KonfiMinDrehzahlM3_GWG",
            "address": "0x47E7",
            "command": "read;0x47E7;1;1;false"
        },
        {
            "name": "KE8_KonfiDPumpeDrehzahlNebenbetriebM3",
            "address": "0x47E8",
            "command": "read;0x47E8;1;'raw'"
        },
        {
            "name": "KE9_KonfiDPumpeMinDrehzahlReduziertM3",
            "address": "0x47E9",
            "command": "read;0x47E9;1;1;false"
        },
        {
            "name": "KF2_KonfiPartyzeitM3",
            "address": "0x47F2",
            "command": "read;0x47F2;1;1;false"
        },
        {
            "name": "KF8_KonfiStartModTRSollredM3",
            "address": "0x47F8",
            "command": "read;0x47F8;1;0.1;true"
        },
        {
            "name": "KF9_KonfiEndeModTRSollredM3",
            "address": "0x47F9",
            "command": "read;0x47F9;1;0.1;true"
        },
        {
            "name": "VorlauftemperaturM3",
            "address": "0x4900",
            "command": "read;0x4900;2;0.1;true"
        },
        {
            "name": "Status_2_M3",
            "address": "0x4904",
            "command": "read;0x4904;1;'raw'"
        },
        {
            "name": "HK_PumpenzustandM3",
            "address": "0x4906",
            "command": "read;0x4906;1;'raw'"
        },
    ],
    "Warmwasser": [
        {
            "name": "Bedien_WW_Solltemperatur",
            "address": "0x6300",
            "command": "read;0x6300;1;1;false"
        },
        {
            "name": "WW_SolltemperaturAktuell",
            "address": "0x6500",
            "command": "read;0x6500;2;0.1;true"
        },
        {
            "name": "WW_Status_NR1",
            "address": "0x650A",
            "command": "read;0x650A;1;'raw'"
        },
        {
            "name": "Speicherladepumpe",
            "address": "0x6513",
            "command": "read;0x6513;1;'raw'"
        },
        {
            "name": "Zirkulationspumpe",
            "address": "0x6515",
            "command": "read;0x6515;1;'raw'"
        },
        {
            "name": "SolarNachlade",
            "address": "0x6551",
            "command": "read;0x6551;1;'raw'"
        },
        {
            "name": "SolarPumpe",
            "address": "0x6552",
            "command": "read;0x6552;1;'raw'"
        },
        {
            "name": "SolarWaerme",
            "address": "0x6560",
            "command": "read;0x6560;4;1;false"
        },
        {
            "name": "Solarkollektortemperatur",
            "address": "0x6564",
            "command": "read;0x6564;2;0.1;true"
        },
        {
            "name": "SolarSpeichertemperatur",
            "address": "0x6566",
            "command": "read;0x6566;2;0.1;true"
        },
        {
            "name": "SolarStunden",
            "address": "0x6568",
            "command": "read;0x6568;2;1;false"
        },
        {
            "name": "K56_KonfiWW_SolltempBereichGWG",
            "address": "0x6756",
            "command": "read;0x6756;1;'raw'"
        },
        {
            "name": "K58_KonfiWW_Solltemperatur2",
            "address": "0x6758",
            "command": "read;0x6758;1;1;false"
        },
        {
            "name": "K59_KonfiWW_EinschaltOffset",
            "address": "0x6759",
            "command": "read;0x6759;1;'raw'"
        },
        {
            "name": "K5B_KonfiAnbindungSpeicher",
            "address": "0x675B",
            "command": "read;0x675B;1;'raw'"
        },
        {
            "name": "K5E_GWG_Ext_Sperren_SLP",
            "address": "0x675E",
            "command": "read;0x675E;1;'raw'"
        },
        {
            "name": "K5F_GWG_Ext_Anfordern_SLP",
            "address": "0x675F",
            "command": "read;0x675F;1;'raw'"
        },
        {
            "name": "K60_KonfiWW_GWG_KesselOffset",
            "address": "0x6760",
            "command": "read;0x6760;1;1;false"
        },
        {
            "name": "K62_KonfiLpumpeNachlauf_GWG",
            "address": "0x6762",
            "command": "read;0x6762;1;1;false"
        },
        {
            "name": "K65_KonfibauartUmschaltventil_D",
            "address": "0x6765",
            "command": "read;0x6765;1;'raw'"
        },
        {
            "name": "K65_KonfibauartUmschaltventil",
            "address": "0x6765",
            "command": "read;0x6765;1;'raw'"
        },
        {
            "name": "K67_KonfiWW_Soll3",
            "address": "0x6767",
            "command": "read;0x6767;1;1;false"
        },
        {
            "name": "K6C_KonfiDrehzahlWW",
            "address": "0x676C",
            "command": "read;0x676C;1;1;false"
        },
        {
            "name": "K6D_KonfiAnzapffunktion",
            "address": "0x676D",
            "command": "read;0x676D;1;1;false"
        },
        {
            "name": "K6F_KonfiBegrenzungWW",
            "address": "0x676F",
            "command": "read;0x676F;1;1;false"
        },
        {
            "name": "K71_KonfiZpumpeBeiWW_Soll1",
            "address": "0x6771",
            "command": "read;0x6771;1;'raw'"
        },
        {
            "name": "K72_KonfiZpumpeBeiWW_Soll2",
            "address": "0x6772",
            "command": "read;0x6772;1;'raw'"
        },
        {
            "name": "K73_KonfiZpumpeIntervallFreigabe",
            "address": "0x6773",
            "command": "read;0x6773;1;'raw'"
        },
        {
            "name": "GWG_AbsolutBegrMaxWWLeistung",
            "address": "0x885C",
            "command": "read;0x885C;1;1;false"
        },
    ],
    "Solar": [
        {
            "name": "SM1_Solarpumpe_Drehzahl",
            "address": "0x0F10",
            "command": "read;0x0F10;1;1;false"
        },
        {
            "name": "K54_Solar_GWG_2010_Info",
            "address": "0x7754",
            "command": "read;0x7754;1;'raw'"
        },
        {
            "name": "K54_Solar_GWG_2010",
            "address": "0x7754",
            "command": "read;0x7754;1;'raw'"
        },
        {
            "name": "GWG_KM_Sachnr_Solarmodul",
            "address": "0xC000",
            "command": "read;0xC000;7;'raw'"
        },
        {
            "name": "GWG_KM_Zusatzdaten_SM1",
            "address": "0xC100",
            "command": "read;0xC100;16;1;false"
        },
        {
            "name": "SM1_K00_Einschalt_KKPumpe",
            "address": "0xCF00",
            "command": "read;0xCF00;1;1;false"
        },
        {
            "name": "SM1_K01_Ausschalt_KKPumpe",
            "address": "0xCF01",
            "command": "read;0xCF01;1;1;false"
        },
        {
            "name": "SM1_K02_Drehzahlsteuerung",
            "address": "0xCF02",
            "command": "read;0xCF02;1;'raw'"
        },
        {
            "name": "SM1_K03_Sollwert_DT_Regler",
            "address": "0xCF03",
            "command": "read;0xCF03;1;1;false"
        },
        {
            "name": "SM1_K04_Reglerverstrkung_dT_Regler",
            "address": "0xCF04",
            "command": "read;0xCF04;1;1;false"
        },
        {
            "name": "SM1_K05_Min_Pumpendrehzahl",
            "address": "0xCF05",
            "command": "read;0xCF05;1;1;false"
        },
        {
            "name": "SM1_K06_Max_Pumpendrehzahl",
            "address": "0xCF06",
            "command": "read;0xCF06;1;1;false"
        },
        {
            "name": "SM1_K07_Intervallfunktion",
            "address": "0xCF07",
            "command": "read;0xCF07;1;'raw'"
        },
        {
            "name": "SM1_K08_Speichermaximaltemperatur",
            "address": "0xCF08",
            "command": "read;0xCF08;1;1;false"
        },
        {
            "name": "SM1_K09_Kollektormaximaltemperatur",
            "address": "0xCF09",
            "command": "read;0xCF09;1;1;false"
        },
        {
            "name": "SM1_K0A_Stagnationszeitreduzierung",
            "address": "0xCF0A",
            "command": "read;0xCF0A;1;1;false"
        },
        {
            "name": "SM1_K0B_Kollektorfrostschutzfunktion",
            "address": "0xCF0B",
            "command": "read;0xCF0B;1;'raw'"
        },
        {
            "name": "SM1_K0C_Delta_T_berwachung",
            "address": "0xCF0C",
            "command": "read;0xCF0C;1;'raw'"
        },
        {
            "name": "SM1_K0D_Nachtzirkulationsberwachung",
            "address": "0xCF0D",
            "command": "read;0xCF0D;1;'raw'"
        },
        {
            "name": "SM1_K0E_Funktionskontrolle_Solarertrag",
            "address": "0xCF0E",
            "command": "read;0xCF0E;1;'raw'"
        },
        {
            "name": "SM1_K0F_Volumenstrom_Max_Drehzahl",
            "address": "0xCF0F",
            "command": "read;0xCF0F;1;0.1;true"
        },
        {
            "name": "SM1_K10_Zieltemperaturregelung",
            "address": "0xCF10",
            "command": "read;0xCF10;1;'raw'"
        },
        {
            "name": "SM1_K11_Speichersolltemperatur",
            "address": "0xCF11",
            "command": "read;0xCF11;1;1;false"
        },
        {
            "name": "SM1_K12_Kollektorminimaltemperatur",
            "address": "0xCF12",
            "command": "read;0xCF12;1;1;false"
        },
        {
            "name": "SM1_K20_NRx_Erweiterte_Regelungsfunktion",
            "address": "0xCF20",
            "command": "read;0xCF20;1;'raw'"
        },
        {
            "name": "SM1_K22_NRx_Einschaltpunkt_dT2_Regler",
            "address": "0xCF22",
            "command": "read;0xCF22;1;1;false"
        },
        {
            "name": "SM1_K23_Ausschaltpunkt_dT2_Regler",
            "address": "0xCF23",
            "command": "read;0xCF23;1;1;false"
        },
        {
            "name": "SM1_K23_NRx_Ausschaltpunkt_dT2_Regler",
            "address": "0xCF23",
            "command": "read;0xCF23;1;1;false"
        },
        {
            "name": "SM1_K24_Einschalttemp_Thermostat",
            "address": "0xCF24",
            "command": "read;0xCF24;1;1;false"
        },
        {
            "name": "SM1_K24_NRx_Einschalttemp_Thermostat",
            "address": "0xCF24",
            "command": "read;0xCF24;1;1;false"
        },
        {
            "name": "SM1_K25_Ausschalttemp_Thermostat",
            "address": "0xCF25",
            "command": "read;0xCF25;1;1;false"
        },
        {
            "name": "SM1_K25_NRx_Ausschalttemp_Thermostat",
            "address": "0xCF25",
            "command": "read;0xCF25;1;1;false"
        },
        {
            "name": "SM1_K26_NRx_Pendelladung",
            "address": "0xCF26",
            "command": "read;0xCF26;1;'raw'"
        },
        {
            "name": "SM1_K26_Pendelladung",
            "address": "0xCF26",
            "command": "read;0xCF26;1;'raw'"
        },
        {
            "name": "SM1_K27_NRx_Pendelladezeit",
            "address": "0xCF27",
            "command": "read;0xCF27;1;1;false"
        },
        {
            "name": "SM1_K27_Pendelladezeit",
            "address": "0xCF27",
            "command": "read;0xCF27;1;1;false"
        },
        {
            "name": "SM1_K28_NRx_Pendelpausenzeit",
            "address": "0xCF28",
            "command": "read;0xCF28;1;1;false"
        },
        {
            "name": "SM1_K28_Pendelpausenzeit",
            "address": "0xCF28",
            "command": "read;0xCF28;1;1;false"
        },
        {
            "name": "NRx_SolarErtrag_0",
            "address": "0xCF30",
            "command": "read;0xCF30;4;0.1;true"
        },
        {
            "name": "NRx_SolarErtrag_1",
            "address": "0xCF30",
            "command": "read;0xCF30;4;0.1;true"
        },
        {
            "name": "NRx_SolarErtrag_2",
            "address": "0xCF30",
            "command": "read;0xCF30;4;0.1;true"
        },
        {
            "name": "NRx_SolarErtrag_3",
            "address": "0xCF30",
            "command": "read;0xCF30;4;0.1;true"
        },
        {
            "name": "NRx_SolarErtrag_4",
            "address": "0xCF30",
            "command": "read;0xCF30;4;0.1;true"
        },
        {
            "name": "NRx_SolarErtrag_5",
            "address": "0xCF30",
            "command": "read;0xCF30;4;0.1;true"
        },
        {
            "name": "NRx_SolarErtrag_6",
            "address": "0xCF30",
            "command": "read;0xCF30;4;0.1;true"
        },
        {
            "name": "NRx_SolarErtrag_7",
            "address": "0xCF30",
            "command": "read;0xCF30;4;0.1;true"
        },
        {
            "name": "SM1_DigitalAusgang_22_Status_GWG",
            "address": "0xCF90",
            "command": "read;0xCF90;20;'raw'"
        },
        {
            "name": "SM1_Sensor_10_Status_GWG",
            "address": "0xCF90",
            "command": "read;0xCF90;20;'raw'"
        },
        {
            "name": "SM1_Sensor_10_Status_Verwendet_GWG",
            "address": "0xCF90",
            "command": "read;0xCF90;20;'raw'"
        },
        {
            "name": "SM1_Sensor_7_Status_GWG",
            "address": "0xCF90",
            "command": "read;0xCF90;20;'raw'"
        },
        {
            "name": "SM1_Sensor_7_Status_Verwendet_GWG",
            "address": "0xCF90",
            "command": "read;0xCF90;20;'raw'"
        },
        {
            "name": "SM1_DigitalAusgang_22_GWG_Laufzeit",
            "address": "0xCF90",
            "command": "read;0xCF90;4;0.00027777778;false"
        },
        {
            "name": "SM1_DigitalAusgang_22_GWG",
            "address": "0xCF90",
            "command": "read;0xCF90;4;'raw'"
        },
        {
            "name": "SM1_Sensor_10_GWG",
            "address": "0xCF90",
            "command": "read;0xCF90;2;0.1;true"
        },
        {
            "name": "SM1_Sensor_7_GWG",
            "address": "0xCF90",
            "command": "read;0xCF90;2;0.1;true"
        },
    ],
    "Brenner": [
        {
            "name": "BetriebsstundenBrenner1",
            "address": "0x0886",
            "command": "read;0x0886;4;0.00027777778;false"
        },
        {
            "name": "BrennerstartsGWGReset",
            "address": "0x088A",
            "command": "read;0x088A;4;0.1;true"
        },
        {
            "name": "BrennerstartsGWG",
            "address": "0x088A",
            "command": "read;0x088A;4;1;false"
        },
        {
            "name": "BetriebsstundenBrennerResetGWG",
            "address": "0x08A7",
            "command": "read;0x08A7;4;0.00027777778;false"
        },
        {
            "name": "BetriebsstundenBrennerBedienungGWG",
            "address": "0x08A7",
            "command": "read;0x08A7;4;0.00027777778;false"
        },
        {
            "name": "K21_KonfiBetriebsstdBrenner_Wartung",
            "address": "0x5721",
            "command": "read;0x5721;1;0.1;true"
        },
        {
            "name": "K21_KonfiBetriebsstdBrennerWart100",
            "address": "0x5721",
            "command": "read;0x5721;1;0.1;true"
        },
        {
            "name": "LetzteBrennerWartung",
            "address": "0x7570",
            "command": "read;0x7570;4;0.1;true"
        },
        {
            "name": "GWG_8853_Brennertyp",
            "address": "0x8853",
            "command": "read;0x8853;1;'raw'"
        },
        {
            "name": "nvoRelayState_Brenner",
            "address": "0xA152",
            "command": "read;0xA152;2;'raw'"
        },
    ],
    "Pumpen und Relais": [
        {
            "name": "RelaisK12",
            "address": "0x0842",
            "command": "read;0x0842;1;'raw'"
        },
        {
            "name": "EA1_Relais0",
            "address": "0x0A95",
            "command": "read;0x0A95;1;'raw'"
        },
        {
            "name": "AM1_Relais0",
            "address": "0x0AA0",
            "command": "read;0x0AA0;1;'raw'"
        },
        {
            "name": "AM1_Relais1",
            "address": "0x0AA1",
            "command": "read;0x0AA1;1;'raw'"
        },
        {
            "name": "K30_KennungIntPumpe",
            "address": "0x5730",
            "command": "read;0x5730;1;'raw'"
        },
        {
            "name": "K30_KennungIntPumpeKM",
            "address": "0x5730",
            "command": "read;0x5730;1;'raw'"
        },
        {
            "name": "K31_DrehzahlIntPumpe",
            "address": "0x5731",
            "command": "read;0x5731;1;1;false"
        },
        {
            "name": "RelaistestGWG2010",
            "address": "0x7500",
            "command": "read;0x7500;1;'raw'"
        },
        {
            "name": "DigitalAusgang_InternePumpe",
            "address": "0x7660",
            "command": "read;0x7660;1;'raw'"
        },
        {
            "name": "InternePumpeDrehzahl",
            "address": "0x7660",
            "command": "read;0x7660;1;1;false"
        },
        {
            "name": "K3E_GWG_Funktion_intPumpe_ExtSperren",
            "address": "0x773E",
            "command": "read;0x773E;1;'raw'"
        },
        {
            "name": "K3F_GWG_Funktion_intPumpe_ExtAnforder",
            "address": "773F",
            "command": "read;773F;1;'raw'"
        },
        {
            "name": "K51_KonfiHydrWeicheIntPumpe",
            "address": "0x7751",
            "command": "read;0x7751;1;'raw'"
        },
        {
            "name": "nvoRelayState_Abgas_WTPumpeGWG",
            "address": "0xA152",
            "command": "read;0xA152;2;'raw'"
        },
        {
            "name": "nvoRelayState_Interne_Pumpe",
            "address": "0xA152",
            "command": "read;0xA152;2;'raw'"
        },
        {
            "name": "nvoRelayState_Pumpe_Ladesystem",
            "address": "0xA152",
            "command": "read;0xA152;2;'raw'"
        },
    ],
    "Bedienung und Betriebsart": [
        {
            "name": "Bedienteil_SW_Index",
            "address": "0x7330",
            "command": "read;0x7330;1;1;false"
        },
        {
            "name": "BedienparameterA1M1FunktionReset",
            "address": "0xA051",
            "command": "read;0xA051;1;'raw'"
        },
        {
            "name": "BedienparameterM2FunktionReset",
            "address": "0xA051",
            "command": "read;0xA051;1;'raw'"
        },
        {
            "name": "BedienparameterM3FunktionReset",
            "address": "0xA051",
            "command": "read;0xA051;1;'raw'"
        },
    ],
    "Externe Module": [
        {
            "name": "EA1_Kontakt0",
            "address": "0x0A90",
            "command": "read;0x0A90;1;'raw'"
        },
        {
            "name": "EA1_Kontakt1",
            "address": "0x0A91",
            "command": "read;0x0A91;1;'raw'"
        },
        {
            "name": "EA1_Kontakt2",
            "address": "0x0A92",
            "command": "read;0x0A92;1;'raw'"
        },
        {
            "name": "EA1_ExternSollwert0_10V",
            "address": "0x0A93",
            "command": "read;0x0A93;2;0.1;true"
        },
        {
            "name": "K32_GWG_Kennung_AM1",
            "address": "0x7732",
            "command": "read;0x7732;1;'raw'"
        },
        {
            "name": "K33_GWG_FunktionAusgang1_AM1",
            "address": "0x7733",
            "command": "read;0x7733;1;'raw'"
        },
        {
            "name": "K34_GWG_FunktionAusgang2_AM1",
            "address": "0x7734",
            "command": "read;0x7734;1;'raw'"
        },
        {
            "name": "K35_GWG_Kennung_EA1",
            "address": "0x7735",
            "command": "read;0x7735;1;'raw'"
        },
        {
            "name": "K36_GWG_FunktionAusgang1_EA1",
            "address": "0x7736",
            "command": "read;0x7736;1;'raw'"
        },
        {
            "name": "K3A_GWG_FunktionEingang1_EA1",
            "address": "0x773A",
            "command": "read;0x773A;1;'raw'"
        },
        {
            "name": "K3B_GWG_FunktionEingang2_EA1",
            "address": "0x773B",
            "command": "read;0x773B;1;'raw'"
        },
        {
            "name": "K3C_GWG_FunktionEingang3_EA1",
            "address": "0x773C",
            "command": "read;0x773C;1;'raw'"
        },
        {
            "name": "K9B_KonfiVT_SolltemperaturExternV100_V333",
            "address": "0x779B",
            "command": "read;0x779B;1;1;false"
        },
        {
            "name": "K9B_KonfiVT_SolltemperaturExternV300",
            "address": "0x779B",
            "command": "read;0x779B;1;1;false"
        },
        {
            "name": "GWG_KM_Sachnr_EA1",
            "address": "0xC007",
            "command": "read;0xC007;7;'raw'"
        },
        {
            "name": "GWG_KM_Sachnr_AM1",
            "address": "0xC00E",
            "command": "read;0xC00E;7;'raw'"
        },
        {
            "name": "GWG_KM_Zusatzdaten_EA1",
            "address": "0xC110",
            "command": "read;0xC110;16;1;false"
        },
        {
            "name": "GWG_KM_Zusatzdaten_AM1",
            "address": "0xC120",
            "command": "read;0xC120;16;1;false"
        },
    ],
    "Fehler und Störungen": [
        {
            "name": "AE_Eingang1",
            "address": "0x0A80",
            "command": "read;0x0A80;1;'raw'"
        },
        {
            "name": "AE_Eingang2",
            "address": "0x0A81",
            "command": "read;0x0A81;1;'raw'"
        },
        {
            "name": "ExtAE_Sammel",
            "address": "0x0A82",
            "command": "read;0x0A82;1;'raw'"
        },
        {
            "name": "AE_Eingang0_10",
            "address": "0x0A86",
            "command": "read;0x0A86;2;0.1;true"
        },
        {
            "name": "K38_KonfiFehlerByteGFA",
            "address": "0x5738",
            "command": "read;0x5738;1;1;false"
        },
        {
            "name": "FehlerHisFA01",
            "address": "0x7590",
            "command": "read;0x7590;9;'raw'"
        },
        {
            "name": "FehlerHisFA02",
            "address": "0x7599",
            "command": "read;0x7599;9;'raw'"
        },
        {
            "name": "FehlerHisFA03",
            "address": "0x75A2",
            "command": "read;0x75A2;9;'raw'"
        },
        {
            "name": "FehlerHisFA04",
            "address": "0x75AB",
            "command": "read;0x75AB;9;'raw'"
        },
        {
            "name": "FehlerHisFA05",
            "address": "0x75B4",
            "command": "read;0x75B4;9;'raw'"
        },
        {
            "name": "FehlerHisFA06",
            "address": "0x75BD",
            "command": "read;0x75BD;9;'raw'"
        },
        {
            "name": "FehlerHisFA07",
            "address": "0x75C6",
            "command": "read;0x75C6;9;'raw'"
        },
        {
            "name": "FehlerHisFA08",
            "address": "0x75CF",
            "command": "read;0x75CF;9;'raw'"
        },
        {
            "name": "FehlerHisFA09",
            "address": "0x75D8",
            "command": "read;0x75D8;9;'raw'"
        },
        {
            "name": "FehlerHisFA10",
            "address": "0x75E1",
            "command": "read;0x75E1;9;'raw'"
        },
        {
            "name": "FehlerHisFA11",
            "address": "0x75EA",
            "command": "read;0x75EA;9;'raw'"
        },
        {
            "name": "FehlerHisFA12",
            "address": "0x75F3",
            "command": "read;0x75F3;9;'raw'"
        },
        {
            "name": "FehlerHisFA13",
            "address": "0x75FC",
            "command": "read;0x75FC;9;'raw'"
        },
        {
            "name": "FehlerHisFA14",
            "address": "0x7605",
            "command": "read;0x7605;9;'raw'"
        },
        {
            "name": "FehlerHisFA15",
            "address": "0x760E",
            "command": "read;0x760E;9;'raw'"
        },
        {
            "name": "FehlerHisFA16",
            "address": "0x7617",
            "command": "read;0x7617;9;'raw'"
        },
        {
            "name": "FehlerHisFA17",
            "address": "0x7620",
            "command": "read;0x7620;9;'raw'"
        },
        {
            "name": "FehlerHisFA18",
            "address": "0x7629",
            "command": "read;0x7629;9;'raw'"
        },
        {
            "name": "FehlerHisFA19",
            "address": "0x7632",
            "command": "read;0x7632;9;'raw'"
        },
        {
            "name": "FehlerHisFA20",
            "address": "0x763B",
            "command": "read;0x763B;9;'raw'"
        },
        {
            "name": "K79_KonfiFehlerManagerV100_V050_D",
            "address": "0x7779",
            "command": "read;0x7779;1;'raw'"
        },
        {
            "name": "K79_KonfiFehlerManagerV300_V333",
            "address": "0x7779",
            "command": "read;0x7779;1;'raw'"
        },
        {
            "name": "K80_KonfiFehlerDelay",
            "address": "0x7780",
            "command": "read;0x7780;1;0.1;true"
        },
        {
            "name": "K8E_I2C_FehlerEEPROM_GWG",
            "address": "0x778E",
            "command": "read;0x778E;1;1;false"
        },
        {
            "name": "valmRPCClearErrorHistoryTable",
            "address": "0xA029",
            "command": "read;0xA029;0;'raw'"
        },
        {
            "name": "nvoAlarm_Fehlercode",
            "address": "0xA132",
            "command": "read;0xA132;1;'raw'"
        },
        {
            "name": "nvoAlarm_Fehlermanager_Teilnehmerliste",
            "address": "0xA132",
            "command": "read;0xA132;1;'raw'"
        },
        {
            "name": "nvoAlarm_Fehlermanager",
            "address": "0xA132",
            "command": "read;0xA132;1;'raw'"
        },
        {
            "name": "nvoProdCState_Fehler_CFDM",
            "address": "0xA395",
            "command": "read;0xA395;1;'raw'"
        },
    ],
    "Sonstiges": [
        {
            "name": "Sachnummer",
            "address": "0x08E0",
            "command": "read;0x08E0;7;'raw'"
        },
        {
            "name": "Gemischte_AT",
            "address": "0x5527",
            "command": "read;0x5527;2;0.1;true"
        },
        {
            "name": "Kesselsoll_eff",
            "address": "0x555A",
            "command": "read;0x555A;2;0.1;true"
        },
        {
            "name": "GWG_Flamme",
            "address": "0x55D3",
            "command": "read;0x55D3;9;'raw'"
        },
        {
            "name": "GWG_Verriegelung",
            "address": "0x55D3",
            "command": "read;0x55D3;1;'raw'"
        },
        {
            "name": "GWG_Flamme1",
            "address": "0x55DD",
            "command": "read;0x55DD;1;'raw'"
        },
        {
            "name": "Nachheizunterdrueckung",
            "address": "0x55FE",
            "command": "read;0x55FE;1;'raw'"
        },
        {
            "name": "K06_KonfiKTMaxGWG",
            "address": "0x5706",
            "command": "read;0x5706;1;1;false"
        },
        {
            "name": "K23_KonfiZeitintervall_Wartung",
            "address": "0x5723",
            "command": "read;0x5723;1;1;false"
        },
        {
            "name": "K23_KonfiZeitintervallWartung",
            "address": "0x5723",
            "command": "read;0x5723;1;1;false"
        },
        {
            "name": "K24_KonfiStatus_Wartung",
            "address": "0x5724",
            "command": "read;0x5724;1;'raw'"
        },
        {
            "name": "K24_KonfiStatusWartung",
            "address": "0x5724",
            "command": "read;0x5724;1;'raw'"
        },
        {
            "name": "K24_KonfiStatusWartungFunktionReset",
            "address": "0x5724",
            "command": "read;0x5724;1;1;false"
        },
        {
            "name": "K28_KonfiIntervallzuendung",
            "address": "0x5728",
            "command": "read;0x5728;1;'raw'"
        },
        {
            "name": "K2F_KonfiEntlueftung",
            "address": "0x572F",
            "command": "read;0x572F;1;'raw'"
        },
        {
            "name": "Beschriftung_HK1",
            "address": "0x7360",
            "command": "read;0x7360;40;'raw'"
        },
        {
            "name": "Beschriftung_HK2",
            "address": "0x738A",
            "command": "read;0x738A;40;'raw'"
        },
        {
            "name": "Beschriftung_HK3",
            "address": "0x73B4",
            "command": "read;0x73B4;40;'raw'"
        },
        {
            "name": "LetzteIntervallWartung",
            "address": "0x756C",
            "command": "read;0x756C;4;0.1;true"
        },
        {
            "name": "KS_Karte_GWG_Rev_F",
            "address": "0x7656",
            "command": "read;0x7656;1;1;false"
        },
        {
            "name": "KS_Karte_GWG_Rev_R",
            "address": "0x7656",
            "command": "read;0x7656;1;1;false"
        },
        {
            "name": "KS_Karte_GWG_Typ",
            "address": "0x7656",
            "command": "read;0x7656;1;1;false"
        },
        {
            "name": "KS_Karte_GWG_Typ1",
            "address": "0x7656",
            "command": "read;0x7656;1;'raw'"
        },
        {
            "name": "Ausgang_HKP_A1",
            "address": "0x7663",
            "command": "read;0x7663;1;'raw'"
        },
        {
            "name": "HKP_A1Drehzahl",
            "address": "0x7663",
            "command": "read;0x7663;1;1;false"
        },
        {
            "name": "Ausgang_HKP_M2",
            "address": "0x7665",
            "command": "read;0x7665;1;'raw'"
        },
        {
            "name": "HKP_M2Drehzahl",
            "address": "0x7665",
            "command": "read;0x7665;1;1;false"
        },
        {
            "name": "Ausgang_HKP_M3",
            "address": "0x7667",
            "command": "read;0x7667;1;'raw'"
        },
        {
            "name": "HKP_M3Drehzahl",
            "address": "0x7667",
            "command": "read;0x7667;1;1;false"
        },
        {
            "name": "K00_Mischererweiterung_KM",
            "address": "0x7700",
            "command": "read;0x7700;1;'raw'"
        },
        {
            "name": "K00_KonfiAnlagenschemaV300_V333",
            "address": "0x7700",
            "command": "read;0x7700;1;'raw'"
        },
        {
            "name": "K01_KonfiAnlagentypGWG",
            "address": "0x7701",
            "command": "read;0x7701;1;'raw'"
        },
        {
            "name": "K3D_GWG_ZPLaufzeit_Kurzzeitbetrieb",
            "address": "0x773D",
            "command": "read;0x773D;1;1;false"
        },
        {
            "name": "K50_Reglervariante",
            "address": "0x7750",
            "command": "read;0x7750;1;'raw'"
        },
        {
            "name": "K52_KonfiWeiche",
            "address": "0x7752",
            "command": "read;0x7752;1;'raw'"
        },
        {
            "name": "K53_RangierungD",
            "address": "0x7753",
            "command": "read;0x7753;1;'raw'"
        },
        {
            "name": "K53_Rangierung",
            "address": "0x7753",
            "command": "read;0x7753;1;'raw'"
        },
        {
            "name": "K76_GWGiKommunikationsmodul_D",
            "address": "0x7776",
            "command": "read;0x7776;1;'raw'"
        },
        {
            "name": "K76_Kommunikationsmodul_GWG",
            "address": "0x7776",
            "command": "read;0x7776;1;'raw'"
        },
        {
            "name": "K77_KonfiVI_TeilnehmernummerV100_V300_D",
            "address": "0x7777",
            "command": "read;0x7777;1;1;false"
        },
        {
            "name": "K77_KonfiVI_TeilnehmernummerV100_V300",
            "address": "0x7777",
            "command": "read;0x7777;1;1;false"
        },
        {
            "name": "K78_KonfiNVKommunikationLONV100GC1",
            "address": "0x7778",
            "command": "read;0x7778;1;'raw'"
        },
        {
            "name": "K7B_Konfi_FunktionUhrSenden",
            "address": "0x777B",
            "command": "read;0x777B;1;'raw'"
        },
        {
            "name": "K7B_KonfiFunktionUhrSenden_3",
            "address": "0x777B",
            "command": "read;0x777B;1;'raw'"
        },
        {
            "name": "K7F_KonfiEinfamilienhaus",
            "address": "0x777F",
            "command": "read;0x777F;1;'raw'"
        },
        {
            "name": "K81_Konfi_FunktionUhr_D",
            "address": "0x7781",
            "command": "read;0x7781;1;'raw'"
        },
        {
            "name": "K81_KonfiFunktionUhr",
            "address": "0x7781",
            "command": "read;0x7781;1;'raw'"
        },
        {
            "name": "K88_KonfiCelsiusFahrenheit",
            "address": "0x7788",
            "command": "read;0x7788;1;'raw'"
        },
        {
            "name": "K8A_KonfiAnzeigebedingungenAktiv",
            "address": "0x778A",
            "command": "read;0x778A;1;'raw'"
        },
        {
            "name": "K8B_KonfiEEPROM_Status",
            "address": "0x778B",
            "command": "read;0x778B;1;1;false"
        },
        {
            "name": "K8C_KonfiSW_StandNR_msb",
            "address": "0x778C",
            "command": "read;0x778C;1;1;false"
        },
        {
            "name": "K8D_KonfiSW_StandNR_lsb",
            "address": "0x778D",
            "command": "read;0x778D;1;1;false"
        },
        {
            "name": "K8F_KonfiZugriffParameterKR",
            "address": "0x778F",
            "command": "read;0x778F;1;1;false"
        },
        {
            "name": "K90_KonfiZeitkonstAussentemperatur",
            "address": "0x7790",
            "command": "read;0x7790;1;1;false"
        },
        {
            "name": "K93_KonfiScotKorrekturAbgaslaenge",
            "address": "0x7793",
            "command": "read;0x7793;1;1;false"
        },
        {
            "name": "K97_Konfi_Aussentemperatur",
            "address": "0x7797",
            "command": "read;0x7797;1;'raw'"
        },
        {
            "name": "KonfiVerwendungAussentemperatur",
            "address": "0x7797",
            "command": "read;0x7797;1;'raw'"
        },
        {
            "name": "K98_KonfiVI_Anlagennummer_D",
            "address": "0x7798",
            "command": "read;0x7798;1;1;false"
        },
        {
            "name": "K98_KonfiVI_Anlagennummer",
            "address": "0x7798",
            "command": "read;0x7798;1;1;false"
        },
        {
            "name": "K9C_KonfiReceiveHeartBeat",
            "address": "0x779C",
            "command": "read;0x779C;1;'raw'"
        },
        {
            "name": "K9F_KonfiDTKMischerkreise",
            "address": "0x779F",
            "command": "read;0x779F;1;1;false"
        },
        {
            "name": "BauartWarmwasser",
            "address": "0x8851",
            "command": "read;0x8851;1;'raw'"
        },
        {
            "name": "GWG_AbsolutBegrMaxHeizLeistung",
            "address": "0x885D",
            "command": "read;0x885D;1;1;false"
        },
        {
            "name": "Node_Domain",
            "address": "0xA000",
            "command": "read;0xA000;6;1;false"
        },
        {
            "name": "Node_Node",
            "address": "0xA000",
            "command": "read;0xA000;1;1;false"
        },
        {
            "name": "Node_Subnet",
            "address": "0xA000",
            "command": "read;0xA000;1;1;false"
        },
        {
            "name": "Neuron_ID",
            "address": "0xA009",
            "command": "read;0xA009;6;'raw'"
        },
        {
            "name": "vlogRPCClearMemberList",
            "address": "0xA009",
            "command": "read;0xA009;0;'raw'"
        },
        {
            "name": "Teilnehmerliste_LON_00",
            "address": "0xA010",
            "command": "read;0xA010;2;'raw'"
        },
        {
            "name": "Teilnehmerliste_LON_01",
            "address": "0xA010",
            "command": "read;0xA010;2;'raw'"
        },
        {
            "name": "Teilnehmerliste_LON_02",
            "address": "0xA010",
            "command": "read;0xA010;2;'raw'"
        },
        {
            "name": "Teilnehmerliste_LON_03",
            "address": "0xA010",
            "command": "read;0xA010;2;'raw'"
        },
        {
            "name": "Teilnehmerliste_LON_04",
            "address": "0xA010",
            "command": "read;0xA010;2;'raw'"
        },
        {
            "name": "Teilnehmerliste_LON_05",
            "address": "0xA010",
            "command": "read;0xA010;2;'raw'"
        },
        {
            "name": "Teilnehmerliste_LON_06",
            "address": "0xA010",
            "command": "read;0xA010;2;'raw'"
        },
        {
            "name": "Teilnehmerliste_LON_07",
            "address": "0xA010",
            "command": "read;0xA010;2;'raw'"
        },
        {
            "name": "Teilnehmerliste_LON_08",
            "address": "0xA010",
            "command": "read;0xA010;2;'raw'"
        },
        {
            "name": "Teilnehmerliste_LON_09",
            "address": "0xA010",
            "command": "read;0xA010;2;'raw'"
        },
        {
            "name": "Teilnehmerliste_LON_10",
            "address": "0xA010",
            "command": "read;0xA010;2;'raw'"
        },
        {
            "name": "Teilnehmerliste_LON_11",
            "address": "0xA010",
            "command": "read;0xA010;2;'raw'"
        },
        {
            "name": "Teilnehmerliste_LON_12",
            "address": "0xA010",
            "command": "read;0xA010;2;'raw'"
        },
        {
            "name": "Teilnehmerliste_LON_13",
            "address": "0xA010",
            "command": "read;0xA010;2;'raw'"
        },
        {
            "name": "Teilnehmerliste_LON_14",
            "address": "0xA010",
            "command": "read;0xA010;2;'raw'"
        },
        {
            "name": "Teilnehmerliste_LON_15",
            "address": "0xA010",
            "command": "read;0xA010;2;'raw'"
        },
        {
            "name": "Sachnummer_LON",
            "address": "0xA011",
            "command": "read;0xA011;7;'raw'"
        },
        {
            "name": "Sachnummer_87c652",
            "address": "0xA03D",
            "command": "read;0xA03D;7;'raw'"
        },
        {
            "name": "Konfi_FunktionReset_GWG",
            "address": "0xA050",
            "command": "read;0xA050;1;'raw'"
        },
        {
            "name": "nciNetConfig1",
            "address": "0xA102",
            "command": "read;0xA102;1;'raw'"
        },
        {
            "name": "nvoTimeSet_Jahr",
            "address": "0xA12B",
            "command": "read;0xA12B;2;'raw'"
        },
        {
            "name": "nvoTimeSet_Minute",
            "address": "0xA12B",
            "command": "read;0xA12B;1;'raw'"
        },
        {
            "name": "nvoTimeSet_Monat",
            "address": "0xA12B",
            "command": "read;0xA12B;1;'raw'"
        },
        {
            "name": "nvoTimeSet_Sekunde",
            "address": "0xA12B",
            "command": "read;0xA12B;1;'raw'"
        },
        {
            "name": "nvoTimeSet_Stunde",
            "address": "0xA12B",
            "command": "read;0xA12B;1;'raw'"
        },
        {
            "name": "nvoTimeSet_Tag",
            "address": "0xA12B",
            "command": "read;0xA12B;1;'raw'"
        },
        {
            "name": "nvoAlarm_Jahr",
            "address": "0xA132",
            "command": "read;0xA132;2;'raw'"
        },
        {
            "name": "nvoAlarm_Minute",
            "address": "0xA132",
            "command": "read;0xA132;1;'raw'"
        },
        {
            "name": "nvoAlarm_Monat",
            "address": "0xA132",
            "command": "read;0xA132;1;'raw'"
        },
        {
            "name": "nvoAlarm_Nr_gestoerterTeilnehmer",
            "address": "0xA132",
            "command": "read;0xA132;1;'raw'"
        },
        {
            "name": "nvoAlarm_Sekunde",
            "address": "0xA132",
            "command": "read;0xA132;1;'raw'"
        },
        {
            "name": "nvoAlarm_Stunde",
            "address": "0xA132",
            "command": "read;0xA132;1;'raw'"
        },
        {
            "name": "nvoAlarm_Tag",
            "address": "0xA132",
            "command": "read;0xA132;1;'raw'"
        },
        {
            "name": "nvoAlarm_Teilnehmernummer",
            "address": "0xA132",
            "command": "read;0xA132;1;'raw'"
        },
        {
            "name": "nvoAlarm_Veraenderung",
            "address": "0xA132",
            "command": "read;0xA132;1;'raw'"
        },
        {
            "name": "nvoAlarm_Anlagennummer",
            "address": "0xA132",
            "command": "read;0xA132;1;'raw'"
        },
        {
            "name": "nvoRelayState_HKP1_Nachtkontakt",
            "address": "0xA152",
            "command": "read;0xA152;2;'raw'"
        },
        {
            "name": "nvoRelayState_HKP1",
            "address": "0xA152",
            "command": "read;0xA152;2;'raw'"
        },
        {
            "name": "nvoRelayState_HKP2_Nachtkontakt",
            "address": "0xA152",
            "command": "read;0xA152;2;'raw'"
        },
        {
            "name": "nvoRelayState_HKP2",
            "address": "0xA152",
            "command": "read;0xA152;2;'raw'"
        },
        {
            "name": "nvoRelayState_HKP3_GWG",
            "address": "0xA152",
            "command": "read;0xA152;2;'raw'"
        },
        {
            "name": "nvoRelayState_HKP3_Nachtkontakt_GWG",
            "address": "0xA152",
            "command": "read;0xA152;2;'raw'"
        },
        {
            "name": "nvoRelayState_Sammelstoerung",
            "address": "0xA152",
            "command": "read;0xA152;2;'raw'"
        },
        {
            "name": "nvoRelayState_SLP",
            "address": "0xA152",
            "command": "read;0xA152;2;'raw'"
        },
        {
            "name": "nvoRelayState_UV_Heizen",
            "address": "0xA152",
            "command": "read;0xA152;2;'raw'"
        },
        {
            "name": "nvoRelayState_UV_Warmwasser",
            "address": "0xA152",
            "command": "read;0xA152;2;'raw'"
        },
        {
            "name": "nvoRelayState_ZP",
            "address": "0xA152",
            "command": "read;0xA152;2;'raw'"
        },
        {
            "name": "nvoRelayState_Zubringerpumpe",
            "address": "0xA152",
            "command": "read;0xA152;2;'raw'"
        },
        {
            "name": "nvoBoilerState_BLR_value",
            "address": "0xA305",
            "command": "read;0xA305;1;0.1;true"
        },
        {
            "name": "nviProdCmd_CFDM_state",
            "address": "0xA380",
            "command": "read;0xA380;1;'raw'"
        },
        {
            "name": "nviProdCmd_CFDM_value",
            "address": "0xA380",
            "command": "read;0xA380;1;0.1;true"
        },
        {
            "name": "nviApplicMode_CFDM",
            "address": "0xA382",
            "command": "read;0xA382;1;'raw'"
        },
        {
            "name": "nviSetpoint_CFDM",
            "address": "0xA383",
            "command": "read;0xA383;2;0.01;true"
        },
        {
            "name": "nvoPWRState_CFDM_state",
            "address": "0xA38F",
            "command": "read;0xA38F;1;'raw'"
        },
        {
            "name": "nvoPWRState_CFDM_value",
            "address": "0xA38F",
            "command": "read;0xA38F;1;0.1;true"
        },
        {
            "name": "nvoEffectSetpt_CFDM",
            "address": "0xA391",
            "command": "read;0xA391;2;0.01;true"
        },
        {
            "name": "nvoProdCState_HarteSperre_CFDM",
            "address": "0xA395",
            "command": "read;0xA395;1;'raw'"
        },
        {
            "name": "nvoProdCState_SP_CFDM",
            "address": "0xA395",
            "command": "read;0xA395;1;'raw'"
        },
        {
            "name": "nvoProdCState_Speicher_CFDM",
            "address": "0xA395",
            "command": "read;0xA395;1;'raw'"
        },
        {
            "name": "nviDHWC_Setpt",
            "address": "0xA3C0",
            "command": "read;0xA3C0;2;0.01;true"
        },
        {
            "name": "nviDHWC_ApplicMode",
            "address": "0xA3C2",
            "command": "read;0xA3C2;1;'raw'"
        },
        {
            "name": "nvoDHWC_EffSetpt",
            "address": "0xA3C5",
            "command": "read;0xA3C5;2;0.01;true"
        },
        {
            "name": "nviHCC1_ApplicMode",
            "address": "0xA400",
            "command": "read;0xA400;1;'raw'"
        },
        {
            "name": "nviHCC1_SpaceSetpt",
            "address": "0xA401",
            "command": "read;0xA401;2;0.01;true"
        },
        {
            "name": "nviHCC1_FlowSetpt",
            "address": "0xA403",
            "command": "read;0xA403;2;0.01;true"
        },
        {
            "name": "nvoHCC1_UnitState",
            "address": "0xA405",
            "command": "read;0xA405;1;'raw'"
        },
        {
            "name": "nvoHCC1_EffRoomSetpt",
            "address": "0xA406",
            "command": "read;0xA406;2;0.01;true"
        },
        {
            "name": "nviHCC2_ApplicMode",
            "address": "0xA440",
            "command": "read;0xA440;1;'raw'"
        },
        {
            "name": "nviHCC2_SpaceSetpt",
            "address": "0xA441",
            "command": "read;0xA441;2;0.01;true"
        },
        {
            "name": "nviHCC2_FlowSetpt",
            "address": "0xA443",
            "command": "read;0xA443;2;0.01;true"
        },
        {
            "name": "nvoHCC2_UnitState",
            "address": "0xA445",
            "command": "read;0xA445;1;'raw'"
        },
        {
            "name": "nvoHCC2_EffRoomSetpt",
            "address": "0xA446",
            "command": "read;0xA446;2;0.01;true"
        },
        {
            "name": "nviHCC3_ApplicMode",
            "address": "0xA480",
            "command": "read;0xA480;1;'raw'"
        },
        {
            "name": "nviHCC3_SpaceSetpt",
            "address": "0xA481",
            "command": "read;0xA481;2;0.01;true"
        },
        {
            "name": "nviHCC3_FlowSetpt",
            "address": "0xA483",
            "command": "read;0xA483;2;0.01;true"
        },
        {
            "name": "nvoHCC3_UnitState",
            "address": "0xA485",
            "command": "read;0xA485;1;'raw'"
        },
        {
            "name": "nvoHCC3_EffRoomSetpt",
            "address": "0xA486",
            "command": "read;0xA486;2;0.01;true"
        },
        {
            "name": "GWG_KM_Sachnr_DAP1",
            "address": "0xC015",
            "command": "read;0xC015;7;'raw'"
        },
        {
            "name": "GWG_KM_Sachnr_Mischer_HK2",
            "address": "0xC023",
            "command": "read;0xC023;7;'raw'"
        },
        {
            "name": "GWG_KM_Sachnr_Mischer_HK3",
            "address": "0xC02A",
            "command": "read;0xC02A;7;'raw'"
        },
        {
            "name": "GWG_KM_Zusatzdaten_DAP1",
            "address": "0xC130",
            "command": "read;0xC130;16;1;false"
        },
        {
            "name": "GWG_KM_Zusatzdaten_DAP2",
            "address": "0xC140",
            "command": "read;0xC140;16;1;false"
        },
        {
            "name": "GWG_KM_Zusatzdaten_Mischer_HK2",
            "address": "0xC150",
            "command": "read;0xC150;16;1;false"
        },
        {
            "name": "GWG_KM_Zusatzdaten_Mischer_HK3",
            "address": "0xC160",
            "command": "read;0xC160;16;1;false"
        },
        {
            "name": "HWHerstellNrRegelung",
            "address": "0xF000",
            "command": "read;0xF000;16;'raw'"
        },
        {
            "name": "HWHerstellNrKessel",
            "address": "0xF010",
            "command": "read;0xF010;16;'raw'"
        },
    ],
}


def send_command(sock, command):
    """Send command and receive response"""
    sock.sendall((command + "\n").encode())
    time.sleep(0.3)  # Wait for response
    
    response = ""
    sock.settimeout(2.0)
    try:
        while True:
            chunk = sock.recv(4096).decode()
            if not chunk:
                break
            response += chunk
            if "\n" in chunk:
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
        
        print(f"\n{'='*60}")
        print(f"Testing category: {cat}")
        print(f"{'='*60}\n")
        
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
    print(f"\n{'='*60}")
    print("SUMMARY")
    print(f"{'='*60}")
    print(f"Total tests: {total}")
    print(f"Success: {success}")
    print(f"Errors: {errors}")
    print(f"Success rate: {success/total*100:.1f}%")
    
    # Save results
    with open('test_results.json', 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print(f"\nResults saved to test_results.json")


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("Usage: python3 test_addresses.py <host> <port> [category]")
        print(f"\nAvailable categories:")
        for cat in TEST_DATA.keys():
            print(f"  - {cat}")
        sys.exit(1)
    
    host = sys.argv[1]
    port = sys.argv[2]
    category = sys.argv[3] if len(sys.argv) > 3 else None
    
    test_category(host, port, category)
