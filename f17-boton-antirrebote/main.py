# Un botón, dos contadores: sin y con antirrebote.
from machine import Pin
import time

DIGITOS = (0x3F, 0x06, 0x5B, 0x4F, 0x66,
           0x6D, 0x7D, 0x07, 0x7F, 0x6F)


def pantalla(clk, dio):
    return Pin(clk, Pin.OUT, value=1), Pin(dio, Pin.OPEN_DRAIN, value=1)


def enviar(pantalla, datos):
    clk, dio = pantalla
    dio.value(0)
    time.sleep_us(5)
    for dato in datos:
        for _ in range(8):
            clk.value(0)
            dio.value(dato & 1)
            time.sleep_us(5)
            clk.value(1)
            time.sleep_us(5)
            dato >>= 1
        clk.value(0)
        dio.value(1)
        time.sleep_us(5)
        clk.value(1)
        time.sleep_us(5)
        clk.value(0)
    dio.value(0)
    time.sleep_us(5)
    clk.value(1)
    time.sleep_us(5)
    dio.value(1)
    time.sleep_us(5)


sin_filtro = pantalla(13, 14)
con_filtro = pantalla(23, 22)
boton = Pin(4, Pin.IN, Pin.PULL_UP)


def mostrar(segmentos, n):
    texto = str(n)
    texto = " " * (4 - len(texto)) + texto
    if len(texto) > 4:
        texto = "----"
    datos = [DIGITOS[int(c)] if "0" <= c <= "9" else
             0x40 if c == "-" else 0 for c in texto]
    enviar(segmentos, [0x40])
    enviar(segmentos, [0xC0] + datos)
    enviar(segmentos, [0x8F])


crudas = 0


def al_bajar(pin):
    global crudas
    crudas += 1


boton.irq(al_bajar, Pin.IRQ_FALLING)

limpias = 0
estable = lectura = 1
cambio = time.ticks_ms()
antes = None
while True:
    ahora = time.ticks_ms()
    valor = boton.value()
    if valor != lectura:
        lectura, cambio = valor, ahora
    quieto = time.ticks_diff(ahora, cambio)
    if lectura != estable and quieto > 50:
        estable = lectura
        if estable == 0:
            limpias += 1
    cuentas = (crudas, limpias)
    if cuentas != antes:
        mostrar(sin_filtro, cuentas[0])
        mostrar(con_filtro, cuentas[1])
        print("sin filtro:", cuentas[0], "| con filtro:", cuentas[1])
        antes = cuentas
    time.sleep_ms(1)
