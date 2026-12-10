# Sensor de estacionamiento: rojo a menos de 20 cm.
from machine import Pin, time_pulse_us
import time

disparo = Pin(5, Pin.OUT, value=0)
eco = Pin(18, Pin.IN)
rojo = Pin(26, Pin.OUT, value=0)

antes = -1
while True:
    disparo.on()
    time.sleep_us(10)
    disparo.off()
    pulso = time_pulse_us(eco, 1, 30_000)
    if pulso > 0:
        cm = pulso // 58  # 58 µs por cm
        rojo.value(cm < 20)
        if cm != antes:
            print("distancia:", cm, "cm")
            antes = cm
    time.sleep_ms(100)
