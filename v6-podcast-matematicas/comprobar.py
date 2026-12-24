"""Corre los cuatro ejemplos del podcast y revisa que cada uno imprima lo esperado."""
import subprocess
import sys
from pathlib import Path

CARPETA = Path(__file__).resolve().parent
ESPERADO = {
    "sumar.py": "12",
    "decidir.py": "Paraguas",
    "contar.py": "5050",
    "distancia.py": "5.0",
}

print(f"Python {sys.version.split()[0]}")
fallas = 0
for archivo, esperado in ESPERADO.items():
    resultado = subprocess.run(
        [sys.executable, str(CARPETA / archivo)],
        capture_output=True, text=True, encoding="utf-8",
    )
    salida = resultado.stdout.strip()
    print(f"== python {archivo} ==")
    print(salida)
    if resultado.returncode != 0 or salida != esperado:
        print(f"FALLA: se esperaba {esperado}")
        if resultado.stderr:
            print(resultado.stderr.strip())
        fallas += 1

if fallas:
    sys.exit(f"{fallas} ejemplo(s) no dieron lo esperado.")
print("OK: cuatro respuestas, cuatro ejemplos.")
