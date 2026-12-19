# El botón hace de aplauso: cada pulsación cambia el foco.
from machine import Pin
import time

boton = Pin(4, Pin.IN, Pin.PULL_UP)
rele = Pin(26, Pin.OUT, value=0)

prendido = False
antes = 1
print("foco: apagado")
while True:
    ahora = boton.value()
    if antes == 1 and ahora == 0:
        prendido = not prendido
        rele.value(prendido)
        print("foco:", "prendido" if prendido else "apagado")
        time.sleep_ms(200)
    antes = ahora
    time.sleep_ms(10)
