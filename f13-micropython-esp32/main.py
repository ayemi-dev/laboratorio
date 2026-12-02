# Parpadeo con MicroPython: LED en el pin 2.
from machine import Pin
import time

led = Pin(2, Pin.OUT)
vuelta = 0

while True:
    vuelta += 1
    led.value(vuelta % 2)
    print("Vuelta", vuelta, "LED:", vuelta % 2)
    time.sleep_ms(500)
