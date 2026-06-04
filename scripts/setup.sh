#!/bin/bash

# setup.sh - Instalar herramientas de auditoría WiFi

sudo apt-get update

# Herramientas principales
sudo apt-get install -y \
    aircrack-ng \
    reaver \
    bully \
    wifite \
    hashcat \
    hcxdumptool \
    hostapd \
    dnsmasq \
    macchanger \
    wireshark \
    tshark

# Herramientas adicionales
sudo apt-get install -y \
    kismet \
    wifi-honey \
    fluxion \
    wifiphisher

echo "[*] Instalación completada. Reinicia para asegurar que los drivers funcionan correctamente."