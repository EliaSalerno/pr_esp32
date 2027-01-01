from machine import ADC, Pin
import time
import math

# Parametri del circuito
BETA = 3950          # coefficiente beta del termistore (dal datasheet)
R0 = 10000           # resistenza del termistore a 25 °C, in ohm
T0 = 273.15 + 25     # 25 °C espressi in kelvin
R_FISSA = 10000      # resistenza in serie, in ohm
VCC = 3.3            # tensione di alimentazione (meglio se misurata)

# ADC sul pin 0, con attenuazione 11 dB
thermistor = ADC(Pin(0))
thermistor.atten(ADC.ATTN_11DB)

while True:
    # Tensione sul pin, da microvolt a volt
    vr = thermistor.read_uv() / 1000000

    # Evita divisioni per zero o logaritmi non validi
    if 0 < vr < VCC:
        # Resistenza del termistore (termistore verso GND)
        rt = R_FISSA * vr / (VCC - vr)

        # Equazione del parametro Beta
        temp_k = 1 / (math.log(rt / R0) / BETA + 1 / T0)
        temp_c = temp_k - 273.15
        temp_f = temp_c * 9 / 5 + 32

        print("Temperatura: {:.2f} C, {:.2f} F, {:.2f} K".format(temp_c, temp_f, temp_k))
    else:
        print("Lettura fuori intervallo: controlla i collegamenti")

    time.sleep(0.5)