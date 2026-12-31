from machine import ADC, Pin
import time

led=Pin(8,Pin.OUT,0)

while True:
    led.off()
    time.sleep(1)
    led.on()
    time.sleep(1)