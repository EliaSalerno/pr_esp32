import json
import serial

with serial.Serial("COM4", 115200, timeout=2) as ser:  # cambia la porta
    while True:
        riga = ser.readline().decode("utf-8", errors="ignore").strip()
        try:
            dati = json.loads(riga)
        except json.JSONDecodeError:
            continue  # salta messaggi di avvio e righe incomplete

        if isinstance(dati, dict) and "celsius" in dati:
            print("Temperatura:", dati["celsius"], "C")
        elif isinstance(dati, dict) and "errore" in dati:
            print("Errore:", dati["errore"])