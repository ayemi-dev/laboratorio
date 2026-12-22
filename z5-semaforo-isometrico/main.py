from machine import Pin
import time

rojo = Pin(25, Pin.OUT)
amarillo = Pin(26, Pin.OUT)
verde = Pin(27, Pin.OUT)

def luz(r, a, v, segundos):
    rojo.value(r)
    amarillo.value(a)
    verde.value(v)
    time.sleep(segundos)

while True:
    luz(0, 0, 1, 3)  # verde
    luz(0, 1, 0, 1)  # amarillo
    luz(1, 0, 0, 3)  # rojo
