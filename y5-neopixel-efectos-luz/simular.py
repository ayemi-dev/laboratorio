"""Corre el main.py real en la computadora y guarda los colores de cada cuadro.

No reescribe ningún efecto: ejecuta main.py tal cual con tres módulos de
mentira (machine, neopixel y time). El reloj de mentira avanza exactamente un
cuadro (1/30 s) en cada tira.write(), así que los colores que dibuja el video
salen del mismo código que corre en el ESP32.

Uso (desde esta carpeta):
    python simular.py --cuadros 750 --salida colores-30.json
    python simular.py --comprobar

Desde otro script (por ejemplo, el compositor del video):
    from simular import cargar
    fx = cargar()                      # funciones de main.py
    color = fx["fuego"](12, 450)       # LED 12 en el cuadro 450
"""

import argparse
import json
import sys
import types
from pathlib import Path

FPS = 30
MAIN = Path(__file__).with_name("main.py")
NOMBRES = ("arcoiris", "persecucion", "respiracion", "fuego", "meteorito")


class Listo(Exception):
    """Se lanza cuando ya se guardaron todos los cuadros pedidos."""


def _correr(cuadros: int) -> tuple[dict, list[list[list[int]]]]:
    estado = {"cuadro": 0}
    guardados: list[list[list[int]]] = []

    def time_ns() -> int:
        # Nanosegundos del cuadro actual, en enteros exactos.
        return estado["cuadro"] * 1_000_000_000 // FPS

    class Pin:
        OUT = 1

        def __init__(self, numero, modo=None):
            self.numero = numero

    class NeoPixel:
        def __init__(self, pin, n, *, bpp=3, timing=1):
            self.n = n
            self.pixeles = [(0, 0, 0)] * n

        def __setitem__(self, i, valor):
            self.pixeles[i] = tuple(valor)

        def __getitem__(self, i):
            return self.pixeles[i]

        def __len__(self):
            return self.n

        def write(self):
            guardados.append([list(p) for p in self.pixeles])
            estado["cuadro"] += 1
            if estado["cuadro"] >= cuadros:
                raise Listo

    machine = types.ModuleType("machine")
    machine.Pin = Pin
    neopixel = types.ModuleType("neopixel")
    neopixel.NeoPixel = NeoPixel
    reloj = types.ModuleType("time")
    reloj.time_ns = time_ns

    espacio: dict = {"__name__": "__main__"}
    originales = {k: sys.modules.get(k) for k in ("machine", "neopixel", "time")}
    sys.modules.update({"machine": machine, "neopixel": neopixel, "time": reloj})
    try:
        exec(compile(MAIN.read_text(encoding="utf-8"), str(MAIN), "exec"), espacio)
    except Listo:
        pass
    finally:
        for k, v in originales.items():
            if v is None:
                sys.modules.pop(k, None)
            else:
                sys.modules[k] = v
    return espacio, guardados


def cargar() -> dict:
    """Las funciones de main.py (las de los efectos, rueda, azar y N)."""
    espacio, _ = _correr(1)
    return {k: espacio[k] for k in (*NOMBRES, "rueda", "azar", "N", "EFECTOS")}


def simular(cuadros: int) -> list[list[list[int]]]:
    return _correr(cuadros)[1]


def comprobar() -> None:
    cuadros = simular(750)
    fx = cargar()
    n = fx["N"]
    assert len(cuadros) == 750 and all(len(c) == n == 60 for c in cuadros)
    for c in cuadros:
        for p in c:
            assert all(isinstance(v, int) and 0 <= v <= 255 for v in p), p
    # Cada ventana de 150 cuadros (5 s) es un efecto, en el orden de EFECTOS,
    # y lo grabado coincide con llamar la función directamente.
    for k, nombre in enumerate(NOMBRES):
        for f in range(150 * k, 150 * k + 150):
            assert cuadros[f] == [list(fx[nombre](i, f)) for i in range(n)], (nombre, f)
    # El meteorito se repite cada 80 cuadros (sirve para el bucle del video).
    for f in range(600, 670):
        assert [fx["meteorito"](i, f) for i in range(n)] == \
               [fx["meteorito"](i, f + 80) for i in range(n)]
    print("OK: 750 cuadros de 60 LEDs, valores de 0 a 255,")
    print("    cinco ventanas de 150 cuadros en orden y meteorito con periodo de 80.")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--cuadros", type=int, default=750)
    p.add_argument("--salida", default="colores-30.json")
    p.add_argument("--comprobar", action="store_true")
    a = p.parse_args()
    if a.comprobar:
        comprobar()
        return
    datos = simular(a.cuadros)
    Path(a.salida).write_text(
        json.dumps({"fps": FPS, "leds": len(datos[0]), "efectos": list(NOMBRES),
                    "cuadros_por_efecto": 150, "cuadros": datos}),
        encoding="utf-8",
    )
    print(f"{len(datos)} cuadros de {len(datos[0])} LEDs en {a.salida}")


if __name__ == "__main__":
    main()
