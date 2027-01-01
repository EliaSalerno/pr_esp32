import json
import os
from datetime import datetime
import serial

PORTA = "COM4"  # cambia con la tua porta
BAUD = 115200
FILE_DATI = "dati.json"


def carica():
    if not os.path.exists(FILE_DATI):
        return []  # il file verrà creato al primo salvataggio
    with open(FILE_DATI, "r", encoding="utf-8") as f:
        return json.load(f)


def salva(letture):
    # scrive su un file temporaneo e poi lo sostituisce all'originale,
    # così un'interruzione non lascia il file a metà
    temporaneo = FILE_DATI + ".tmp"
    with open(temporaneo, "w", encoding="utf-8") as f:
        json.dump(letture, f, indent=2)
    os.replace(temporaneo, FILE_DATI)


letture = carica()
print("Letture già presenti:", len(letture))

try:
    with serial.Serial(PORTA, BAUD, timeout=2) as ser:
        print("In ascolto, premi Ctrl+C per uscire")
        while True:
            riga = ser.readline().decode("utf-8", errors="ignore").strip()
            try:
                dati = json.loads(riga)
            except json.JSONDecodeError:
                continue  # riga vuota, incompleta o non JSON

            if isinstance(dati, dict) and "celsius" in dati:
                dati["data_ora"] = datetime.now().isoformat(timespec="seconds")
                letture.append(dati)
                salva(letture)
                print(dati)
except serial.SerialException as errore:
    print("Problema con la porta seriale:", errore)
except KeyboardInterrupt:
    print("Chiusura")