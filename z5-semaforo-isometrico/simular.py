"""Corre el main.py real del semáforo en la computadora y guarda cuándo prende cada LED.

No reescribe nada del programa: ejecuta main.py tal cual con dos módulos de
mentira (machine y time). time.sleep() no espera de verdad: adelanta un reloj
de mentira, así que en un instante se obtiene la línea de tiempo exacta que
seguiría el ESP32. También anota qué renglón de main.py está corriendo en cada
tramo (sirve para iluminar el renglón en el video).

Uso (desde esta carpeta):
    python simular.py --comprobar
    python simular.py --segundos 21 --salida tiempos.json
"""

import argparse
import json
import sys
import types
from pathlib import Path

MAIN = Path(__file__).with_name("main.py")
PINES = {25: "rojo", 26: "amarillo", 27: "verde"}


class Listo(Exception):
    """Se lanza cuando el reloj de mentira llega a los segundos pedidos."""


def simular(segundos: float) -> dict:
    reloj = {"t": 0.0}
    salidas: dict[int, int] = {}
    tramos: list[dict] = []
    pines_creados: dict[int, int] = {}

    class Pin:
        OUT = 1

        def __init__(self, numero, modo=None):
            self.numero = numero
            pines_creados[numero] = modo
            salidas[numero] = 0

        def value(self, x=None):
            if x is None:
                return salidas[self.numero]
            salidas[self.numero] = 1 if x else 0

        def on(self):
            self.value(1)

        def off(self):
            self.value(0)

    def sleep(s):
        # El renglón del ciclo que llamó a luz() (dos marcos arriba).
        renglon = sys._getframe(2).f_lineno
        inicio = reloj["t"]
        fin = min(inicio + s, segundos)
        tramos.append({
            "inicio": round(inicio, 3),
            "fin": round(fin, 3),
            "renglon": renglon,
            **{nombre: salidas.get(n, 0) for n, nombre in PINES.items()},
        })
        reloj["t"] = inicio + s
        if reloj["t"] >= segundos:
            raise Listo

    machine = types.ModuleType("machine")
    machine.Pin = Pin
    tiempo = types.ModuleType("time")
    tiempo.sleep = sleep

    originales = {k: sys.modules.get(k) for k in ("machine", "time")}
    sys.modules.update({"machine": machine, "time": tiempo})
    try:
        exec(compile(MAIN.read_text(encoding="utf-8"), str(MAIN), "exec"),
             {"__name__": "__main__"})
    except Listo:
        pass
    finally:
        for k, v in originales.items():
            if v is None:
                sys.modules.pop(k, None)
            else:
                sys.modules[k] = v
    return {"pines": {str(n): ("OUT" if m == Pin.OUT else m) for n, m in pines_creados.items()},
            "tramos": tramos}


def comprobar() -> None:
    datos = simular(21)
    assert datos["pines"] == {"25": "OUT", "26": "OUT", "27": "OUT"}, datos["pines"]
    esperado = [("verde", 3, 15), ("amarillo", 1, 16), ("rojo", 3, 17)] * 3
    tramos = datos["tramos"]
    assert len(tramos) == len(esperado), len(tramos)
    t = 0
    for tramo, (color, dur, renglon) in zip(tramos, esperado):
        prendidos = [c for c in PINES.values() if tramo[c]]
        assert prendidos == [color], (tramo, color)
        assert tramo["inicio"] == t and tramo["fin"] == t + dur, tramo
        assert tramo["renglon"] == renglon, tramo
        t += dur
    print("OK: pines 25, 26 y 27 como salida; un solo LED a la vez;")
    print("    verde 3 s (renglón 15), amarillo 1 s (16), rojo 3 s (17); ciclo de 7 s.")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--segundos", type=float, default=21)
    p.add_argument("--salida", default="tiempos.json")
    p.add_argument("--comprobar", action="store_true")
    a = p.parse_args()
    if a.comprobar:
        comprobar()
        return
    datos = simular(a.segundos)
    Path(a.salida).write_text(json.dumps(datos, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{len(datos['tramos'])} tramos en {a.salida}")


if __name__ == "__main__":
    main()
