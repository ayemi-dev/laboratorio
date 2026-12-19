# Para Elisa (Beethoven, 1810; dominio público) en un buzzer pasivo.
from machine import Pin, PWM
import time

NOTAS = {
    "do4": 262, "mi4": 330, "sol#4": 415,
    "la4": 440, "si4": 494, "do5": 523,
    "re5": 587, "re#5": 622, "mi5": 659,
}
MELODIA = [
    ("mi5", 1), ("re#5", 1), ("mi5", 1), ("re#5", 1), ("mi5", 1),
    ("si4", 1), ("re5", 1), ("do5", 1), ("la4", 2),
    ("do4", 1), ("mi4", 1), ("la4", 1), ("si4", 2),
    ("mi4", 1), ("sol#4", 1), ("si4", 1), ("do5", 2),
    ("mi4", 1), ("mi5", 1), ("re#5", 1), ("mi5", 1), ("re#5", 1),
    ("mi5", 1), ("si4", 1), ("re5", 1), ("do5", 1), ("la4", 3),
]
PULSO = 180  # milisegundos de un tiempo

buzzer = PWM(Pin(25), freq=440, duty_u16=0)

while True:
    for nota, tiempos in MELODIA:
        buzzer.freq(NOTAS[nota])
        buzzer.duty_u16(32768)
        print(nota, NOTAS[nota])
        time.sleep_ms(tiempos * PULSO - 20)
        buzzer.duty_u16(0)
        time.sleep_ms(20)
    print("fin")
    time.sleep_ms(3000)
