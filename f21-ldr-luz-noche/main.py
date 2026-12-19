# Luz de noche: una fotorresistencia (LDR) prende un LED.
from machine import ADC, Pin
import time

# Con menos de UMBRAL lux, el LED se prende.
UMBRAL = 50  # lux

# Atributos de la fotorresistencia de Wokwi: rl10 y gamma.
RL10 = 50_000  # ohms con 10 lux
GAMMA = 0.7

sensor = ADC(Pin(34), atten=ADC.ATTN_11DB)
led = Pin(26, Pin.OUT)


def leer_lux():
    lectura = sensor.read_u16()  # de 0 a 65535
    lectura = min(max(lectura, 1), 65_534)
    ohms = 10_000 * lectura / (65_535 - lectura)
    return (RL10 * 10 ** GAMMA / ohms) ** (1 / GAMMA)


antes = None
while True:
    lux = leer_lux()
    oscuro = lux < UMBRAL
    led.value(oscuro)
    if oscuro != antes:
        estado = "prendido" if oscuro else "apagado"
        print("LED", estado, round(lux), "lux")
        antes = oscuro
    time.sleep_ms(100)
