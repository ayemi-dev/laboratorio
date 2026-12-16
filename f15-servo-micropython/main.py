# Un servo que sigue a la perilla.
from machine import Pin, ADC, PWM
import time

perilla = ADC(Pin(34), atten=ADC.ATTN_11DB)
servo = PWM(Pin(18), freq=50, duty_u16=1638)

antes = -1
while True:
    lectura = perilla.read_u16()  # 0 a 65535
    angulo = lectura * 180 // 65535  # 0 a 180
    pulso = 500_000 + angulo * 2_000_000 // 180
    servo.duty_ns(pulso)  # de 0.5 a 2.5 ms
    if angulo != antes:
        print("ángulo:", angulo)
        antes = angulo
    time.sleep_ms(20)
