"""Ejecuta el main.py real en la computadora y guarda los colores de cada cuadro.

No reescribe el algoritmo: carga main.py tal cual con tres módulos de mentira
(machine, neopixel y time). El reloj de mentira avanza exactamente un cuadro de
video en cada tira.write(), así que los colores del render salen del mismo código
que corre en el ESP32.

Uso (desde esta carpeta):
    python colores.py --fps 30 --segundos 33 --salida colores.json
"""

import argparse
import json
import runpy
import sys
import types
from pathlib import Path


class Listo(Exception):
    """Se lanza cuando ya se guardaron todos los cuadros pedidos."""


def simular(fps: int, cuadros: int) -> list[list[list[int]]]:
    estado = {"cuadro": 0}
    guardados: list[list[list[int]]] = []

    def time_ns() -> int:
        # Nanosegundos del cuadro actual, en enteros exactos (sin redondeo acumulado).
        return estado["cuadro"] * 1_000_000_000 // fps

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

    originales = {k: sys.modules.get(k) for k in ("machine", "neopixel", "time")}
    sys.modules.update({"machine": machine, "neopixel": neopixel, "time": reloj})
    try:
        runpy.run_path(str(Path(__file__).with_name("main.py")), run_name="__main__")
    except Listo:
        pass
    finally:
        for k, v in originales.items():
            if v is None:
                sys.modules.pop(k, None)
            else:
                sys.modules[k] = v
    return guardados


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--fps", type=int, default=30)
    p.add_argument("--segundos", type=float, default=3)
    p.add_argument("--salida", default="colores.json")
    a = p.parse_args()
    cuadros = round(a.fps * a.segundos)
    datos = simular(a.fps, cuadros)
    for c in datos:
        for r, g, b in c:
            assert 0 <= r <= 255 and 0 <= g <= 255 and 0 <= b <= 255
    Path(a.salida).write_text(
        json.dumps({"fps": a.fps, "leds": len(datos[0]), "cuadros": datos}),
        encoding="utf-8",
    )
    print(f"{len(datos)} cuadros de {len(datos[0])} LEDs en {a.salida}")


if __name__ == "__main__":
    main()
