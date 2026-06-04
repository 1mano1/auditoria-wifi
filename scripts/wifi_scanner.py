#!/usr/bin/env python3
"""
WiFi Security Scanner
Escanea redes WiFi cercanas e identifica vulnerabilidades comunes.
Solo para auditoría de seguridad en redes propias.
"""

import subprocess
import re
import json
from datetime import datetime

def run_command(cmd):
    try:
        return subprocess.check_output(cmd, shell=True, text=True)
    except:
        return ""

def scan_networks():
    print("[*] Escaneando redes WiFi cercanas...")
    
    # Usar iwlist para escanear
    result = run_command("iwlist wlan0 scan")
    
    networks = []
    current_net = {}
    
    for line in result.split('\n'):
        if 'Cell' in line and 'Address:' in line:
            if current_net:
                networks.append(current_net)
            current_net = {'mac': line.split('Address: ')[1].strip()}
        elif 'ESSID:' in line:
            essid = re.search(r'ESSID:"([^"]*)"', line)
            if essid:
                current_net['ssid'] = essid.group(1)
        elif 'Encryption key:' in line:
            current_net['encrypted'] = 'on' in line
        elif 'IE: WPA' in line:
            current_net['wpa_version'] = line.strip()
        elif 'WPS' in line or 'WSC' in line:
            current_net['wps_enabled'] = True
    
    if current_net:
        networks.append(current_net)
    
    return networks

def analyze_security(network):
    risks = []
    
    if not network.get('encrypted'):
        risks.append("CRÍTICO: Red abierta sin encriptación")
    
    if 'WPA' not in str(network.get('wpa_version', '')):
        if 'WEP' in str(network):
            risks.append("CRÍTICO: Usa WEP (obsoleto y vulnerable)")
    
    if network.get('wps_enabled'):
        risks.append("ALTO: WPS habilitado (vulnerable a ataques PIN)")
    
    if network.get('ssid') in ['', ' '] or not network.get('ssid'):
        risks.append("MEDIO: SSID oculto (puede indicar intento de seguridad por oscuridad)")
    
    return risks

def generate_report(networks):
    report = {
        'scan_date': datetime.now().isoformat(),
        'networks_found': len(networks),
        'networks': []
    }
    
    for net in networks:
        net_report = {
            'ssid': net.get('ssid', 'OCULTO'),
            'mac': net.get('mac', 'N/A'),
            'security': net.get('wpa_version', 'Desconocida'),
            'vulnerabilities': analyze_security(net)
        }
        report['networks'].append(net_report)
    
    with open('/tmp/wifi_scan_report.json', 'w') as f:
        json.dump(report, f, indent=2)
    
    return report

def main():
    print("=" * 50)
    print("WiFi Security Scanner - Auditoría de Redes Propias")
    print("=" * 50)
    
    networks = scan_networks()
    
    if not networks:
        print("[!] No se encontraron redes. ¿Tienes permisos de root?")
        return
    
    print(f"\n[*] Redes encontradas: {len(networks)}")
    print("-" * 50)
    
    for net in networks:
        ssid = net.get('ssid', 'OCULTO')
        mac = net.get('mac', 'N/A')
        print(f"\nSSID: {ssid}")
        print(f"MAC: {mac}")
        
        risks = analyze_security(net)
        if risks:
            print("Vulnerabilidades detectadas:")
            for risk in risks:
                print(f"  - {risk}")
        else:
            print("  ✓ No se detectaron vulnerabilidades obvias")
    
    report = generate_report(networks)
    print(f"\n[*] Reporte guardado en: /tmp/wifi_scan_report.json")

if __name__ == "__main__":
    main()