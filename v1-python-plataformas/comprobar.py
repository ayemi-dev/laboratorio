"""Juega el nivel completo: corre saltos.py, choca con jefe.py y lo vence con cuatro espacios.

Uso, desde la carpeta donde están saltos.py, jefe.py y este archivo:

    python comprobar.py

No cambia saltos.py ni jefe.py: el jefe corregido se prueba en una carpeta temporal.
"""

import os
import subprocess
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ENTORNO = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUTF8": "1"}

SALIDA_SALTOS = ["Hola, mundo", "Sigues vivo", "0", "1", "2", "¡Doble!"]
SALIDA_JEFE = ["¡Vencido!"]


def correr(archivo: str, carpeta: Path) -> subprocess.CompletedProcess:
    """Corre un archivo de Python como lo harías tú: python <archivo>."""
    return subprocess.run(
        [sys.executable, archivo],
        cwd=carpeta,
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=ENTORNO,
    )


def fallar(motivo: str) -> None:
    print(f"FALLA: {motivo}")
    sys.exit(1)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    print(f"Python {sys.version.split()[0]}")

    # Los cinco saltos: print, variable, if, for y def.
    print("== python saltos.py ==")
    saltos = correr("saltos.py", AQUI)
    print(saltos.stdout, end="")
    if saltos.returncode != 0:
        print(saltos.stderr, end="")
        fallar("saltos.py no terminó bien.")
    if saltos.stdout.splitlines() != SALIDA_SALTOS:
        fallar("saltos.py no imprimió lo esperado.")

    # El jefe: la línea 3 no tiene sangría.
    print("== python jefe.py ==")
    jefe = correr("jefe.py", AQUI)
    # Python escribe la ruta completa del archivo; se deja solo el nombre para no mostrar tus carpetas.
    error = jefe.stderr.replace(str(AQUI) + os.sep, "")
    print(error, end="")
    renglones = error.strip().splitlines()
    if jefe.returncode == 0 or not renglones or not renglones[-1].startswith("IndentationError"):
        fallar("jefe.py debía fallar con IndentationError.")

    # Se vence con cuatro espacios al inicio de la línea 3.
    print("== jefe.py con cuatro espacios en la línea 3 ==")
    lineas = (AQUI / "jefe.py").read_text(encoding="utf-8").splitlines()
    lineas[2] = "    " + lineas[2]
    with tempfile.TemporaryDirectory() as temporal:
        carpeta = Path(temporal)
        (carpeta / "jefe.py").write_text("\n".join(lineas) + "\n", encoding="utf-8")
        vencido = correr("jefe.py", carpeta)
    print(vencido.stdout, end="")
    if vencido.returncode != 0 or vencido.stdout.splitlines() != SALIDA_JEFE:
        print(vencido.stderr, end="")
        fallar("el jefe corregido no imprimió lo esperado.")

    print("OK: cinco saltos y jefe vencido.")


if __name__ == "__main__":
    main()
