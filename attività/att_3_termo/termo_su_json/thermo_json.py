from machine import ADC, Pin
import time
import math
import json

thermistor = ADC(Pin(0))
thermistor.atten(ADC.ATTN_11DB)

while True:
    vr = thermistor.read_uv() / 1000000

    if 0 < vr < 3.3:
        rt = 10000 * vr / (3.3 - vr)
        temp_k = 1 / (math.log(rt / 10000) / 3950 + 1 / 298.15)
        temp_c = temp_k - 273.15

        dati = {
            "celsius": round(temp_c, 2),
            "fahrenheit": round(temp_c * 9 / 5 + 32, 2),
            "kelvin": round(temp_k, 2)
        }
    else:
        dati = {"errore": "lettura fuori intervallo"}

    print(json.dumps(dati))
    time.sleep(0.5)