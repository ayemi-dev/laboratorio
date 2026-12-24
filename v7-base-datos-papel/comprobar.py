"""Comprueba el fichero completo: corre fichas.py y revisa cada resultado.

Uso, desde la carpeta donde están fichero.sql, consultas.sql, fichas.py y este archivo:

    python comprobar.py

No crea ni cambia archivos: la base de fichas.py vive en memoria.
"""

import os
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ENTORNO = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUTF8": "1"}

# Lo que debe salir de cada consulta, en el orden de consultas.sql.
ESPERADO = {
    "INSERT INTO piezas VALUES (3, 'Motor', 6, 2);": ["Error: UNIQUE constraint failed: piezas.id"],
    "SELECT * FROM piezas;": [
        "1|LED|40|1",
        "2|Resistencia|120|1",
        "3|Servo|4|2",
        "4|Botón|25|1",
        "5|ESP32|2|2",
    ],
    "SELECT nombre FROM piezas WHERE cantidad < 10;": ["Servo", "ESP32"],
    "SELECT nombre, color FROM piezas JOIN cajones ON piezas.cajon = cajones.id;": [
        "LED|Rojo",
        "Resistencia|Rojo",
        "Servo|Azul",
        "Botón|Rojo",
        "ESP32|Azul",
    ],
}


def fallar(motivo: str) -> None:
    print(f"FALLA: {motivo}")
    sys.exit(1)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    print(f"Python {sys.version.split()[0]}")

    corrida = subprocess.run(
        [sys.executable, "fichas.py"],
        cwd=AQUI,
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=ENTORNO,
    )
    print(corrida.stdout, end="")
    if corrida.returncode != 0:
        print(corrida.stderr, end="")
        fallar("fichas.py no terminó bien.")

    renglones = corrida.stdout.splitlines()
    if not renglones or not renglones[0].startswith("SQLite 3."):
        fallar("el primer renglón debía ser la versión de SQLite.")

    # Junta los renglones de cada consulta bajo su «== consulta ==».
    resultados, actual = {}, None
    for renglon in renglones[1:]:
        if renglon.startswith("== ") and renglon.endswith(" =="):
            actual = renglon[3:-3]
            resultados[actual] = []
        elif actual is not None:
            resultados[actual].append(renglon)

    if list(resultados) != list(ESPERADO):
        fallar("las consultas no son las de consultas.sql, o salieron en otro orden.")
    for sql, filas in ESPERADO.items():
        # Las consultas no llevan ORDER BY: se comparan las filas, no su posición.
        if sorted(resultados[sql]) != sorted(filas):
            fallar(f"«{sql}» no dio lo esperado.")

    print("OK: el sello, SELECT, WHERE y JOIN dieron lo esperado.")


if __name__ == "__main__":
    main()
