"""El desborde del vuelo 501, en pequeño.

Un número de 64 bits (un float de Python) se convierte a un entero de 16 bits con signo,
que solo guarda de -32768 a 32767.

- sin_validar(): convierte sin revisar el rango. ctypes no revisa desbordes: se queda con
  los 16 bits de abajo y devuelve otro número, sin avisar.
- a16(): valida el rango antes de convertir. Si el número no cabe, lo deja en el límite
  más cercano (saturar) y el programa sigue con el mejor valor posible.

Uso:
    python desborde.py
    python desborde.py --comprobar
"""

import sys
from ctypes import c_int16


def sin_validar(x):
    return c_int16(int(x)).value


def a16(x):
    x = max(-32768, min(x, 32767))
    return int(x)


PRUEBAS = (1200.5, 32767.0, 40000.0, 70000.0, -50000.0)


def tabla():
    print(f"{'valor (64 bits)':>16} | {'sin validar':>11} | {'a16()':>7}")
    print("-" * 41)
    for bh in PRUEBAS:
        print(f"{bh:>16} | {sin_validar(bh):>11} | {a16(bh):>7}")


def comprobar():
    # Dentro del rango, las dos dan lo mismo.
    assert sin_validar(1200.5) == a16(1200.5) == 1200
    assert sin_validar(32767.0) == a16(32767.0) == 32767
    # Fuera del rango, sin validar da otro número; a16() se queda en el límite.
    assert sin_validar(40000.0) == -25536
    assert a16(40000.0) == 32767
    assert sin_validar(70000.0) == 4464
    assert a16(-50000.0) == -32768
    # Un float de Python ocupa 8 bytes (64 bits); c_int16, 2 bytes (16 bits).
    import ctypes
    import inspect
    assert ctypes.sizeof(ctypes.c_double) == 8 and ctypes.sizeof(c_int16) == 2
    # Las tres líneas de a16() caben en pantalla (34 caracteres o menos).
    lineas = inspect.getsource(a16).rstrip("\n").split("\n")
    assert len(lineas) == 3, lineas
    assert max(len(l) for l in lineas) <= 34, lineas
    print("OK: sin validar, 40000.0 se vuelve -25536; con a16(), 32767.")


if __name__ == "__main__":
    if "--comprobar" in sys.argv:
        comprobar()
    else:
        tabla()
