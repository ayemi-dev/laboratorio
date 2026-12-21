from machine import Pin
import neopixel, time
tira = neopixel.NeoPixel(Pin(2, Pin.OUT), 30)
def luz(x):
    return max(0, 250 - abs(x % 750 - 250))
while True:
    for i in range(30):
        x = i * 25 + time.time_ns() // 4000000
        tira[i] = (luz(x), luz(x-250), luz(x-500))
    tira.write()
