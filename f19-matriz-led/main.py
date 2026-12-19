# Matriz LED 8x8 con MAX7219: corazón que late y AYEMI.
from machine import Pin, SPI
import max7219
import time

spi = SPI(2, 10_000_000, polarity=1, phase=0,
          sck=Pin(18), mosi=Pin(23))
cs = Pin(5, Pin.OUT)
matriz = max7219.Matrix8x8(spi, cs, 1)

GRANDE = (
    "01100110",
    "11111111",
    "11111111",
    "11111111",
    "01111110",
    "00111100",
    "00011000",
    "00000000",
)
CHICO = (
    "00000000",
    "00100100",
    "01111110",
    "01111110",
    "00111100",
    "00011000",
    "00000000",
    "00000000",
)


def dibujar(figura):
    matriz.fill(0)
    for y, fila in enumerate(figura):
        for x, punto in enumerate(fila):
            matriz.pixel(x, y, int(punto))
    matriz.show()


while True:
    print("latido")
    for _ in range(6):
        dibujar(GRANDE)
        time.sleep_ms(300)
        dibujar(CHICO)
        time.sleep_ms(300)
    print("AYEMI")
    for x in range(8, -41, -1):
        matriz.fill(0)
        matriz.text("AYEMI", x, 0, 1)
        matriz.show()
        time.sleep_ms(70)
