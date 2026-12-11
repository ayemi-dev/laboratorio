# Arcoíris que corre: tira de 16 LEDs en el pin 2.
from machine import Pin
from neopixel import NeoPixel
import time

N = 16
tira = NeoPixel(Pin(2, Pin.OUT), N)

def rueda(p):
    p = p % 255
    if p < 85:
        return (255 - p * 3, p * 3, 0)
    if p < 170:
        p -= 85
        return (0, 255 - p * 3, p * 3)
    p -= 170
    return (p * 3, 0, 255 - p * 3)

paso = 0
while True:
    for i in range(N):
        tira[i] = rueda(i * 255 // N + paso)
    tira.write()
    paso = (paso + 5) % 255
    time.sleep_ms(30)
