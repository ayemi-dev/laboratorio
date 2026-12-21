# Cinco efectos de luz para una tira de 60 LEDs NeoPixel.
# Cada efecto es una función: recibe i (el número de LED)
# y f (el cuadro, 30 por segundo) y da (rojo, verde, azul).
from machine import Pin
import neopixel, time

N = 60
tira = neopixel.NeoPixel(Pin(2, Pin.OUT), N)


def rueda(x):
    # 768 pasos: de rojo a verde, a azul y de vuelta a rojo
    x %= 768
    if x < 256:
        return (255 - x, x, 0)
    if x < 512:
        return (0, 511 - x, x - 256)
    return (x - 512, 0, 767 - x)


def azar(n):
    # Ruido de 0 a 255 sin el módulo random:
    # el mismo n siempre da el mismo valor.
    return (n * 2654435761 & 0xFFFFFFFF) >> 24


def arcoiris(i, f):
    x = i * 768 // N + f * 12
    return rueda(x)


def persecucion(i, f):
    b = (i - f // 3) % 4 == 0
    return (0, 190 * b, 255 * b)


def respiracion(i, f):
    b = abs(f * 6 % 510 - 255)
    return (b // 4, b // 3, b)


def fuego(i, f):
    a = azar(i + f // 3 * N) | 96
    return (a, a * a // 400, 0)


def meteorito(i, f):
    k = max(0, 15 - (f - i) % 80)
    return (k * 17, k * k, k * 17)


EFECTOS = (arcoiris, persecucion, respiracion,
           fuego, meteorito)

t0 = time.time_ns()
while True:
    f = (time.time_ns() - t0) // 33333333
    efecto = EFECTOS[f // 150 % 5]  # 5 s cada uno
    for i in range(N):
        tira[i] = efecto(i, f)
    tira.write()
