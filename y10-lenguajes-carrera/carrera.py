"""Carrera de lenguajes en tu terminal (Laboratorio Ayemi, y10-lenguajes-carrera).

Dibuja con texto el top 8 de lenguajes más usados de la Encuesta de Desarrolladores de
Stack Overflow, de 2019 a 2025, año por año. Las cifras son las publicadas, tal cual
(grupo «All Respondents»); las fuentes están en README.md.

Uso:
    python carrera.py              # la carrera, un año cada 1.5 s
    python carrera.py --sin-pausa  # todo de una vez, sin esperar
    python carrera.py --anio 2024  # un solo año

Solo usa la biblioteca estándar de Python 3.
"""

import sys
import time

# Top 8 oficial de cada año: (lenguaje tal como lo muestra la página, porcentaje publicado).
DATOS = {
    2019: [("JavaScript", "67.8"), ("HTML/CSS", "63.5"), ("SQL", "54.4"), ("Python", "41.7"),
           ("Java", "41.1"), ("Bash/Shell/PowerShell", "36.6"), ("C#", "31.0"), ("PHP", "26.4")],
    2020: [("JavaScript", "67.7"), ("HTML/CSS", "63.1"), ("SQL", "54.7"), ("Python", "44.1"),
           ("Java", "40.2"), ("Bash/Shell/PowerShell", "33.1"), ("C#", "31.4"), ("PHP", "26.2")],
    2021: [("JavaScript", "64.96"), ("HTML/CSS", "56.07"), ("Python", "48.24"), ("SQL", "47.08"),
           ("Java", "35.35"), ("Node.js", "33.91"), ("TypeScript", "30.19"), ("C#", "27.86")],
    2022: [("JavaScript", "65.36"), ("HTML/CSS", "55.08"), ("SQL", "49.43"), ("Python", "48.07"),
           ("TypeScript", "34.83"), ("Java", "33.27"), ("Bash/Shell", "29.07"), ("C#", "27.98")],
    2023: [("JavaScript", "63.61"), ("HTML/CSS", "52.97"), ("Python", "49.28"), ("SQL", "48.66"),
           ("TypeScript", "38.87"), ("Bash/Shell (all shells)", "32.37"), ("Java", "30.55"),
           ("C#", "27.62")],
    2024: [("JavaScript", "62.3"), ("HTML/CSS", "52.9"), ("Python", "51"), ("SQL", "51"),
           ("TypeScript", "38.5"), ("Bash/Shell", "33.9"), ("Java", "30.3"), ("C#", "27.1")],
    2025: [("JavaScript", "66"), ("HTML/CSS", "61.9"), ("SQL", "58.6"), ("Python", "57.9"),
           ("Bash/Shell", "48.7"), ("TypeScript", "43.6"), ("Java", "29.4"), ("C#", "27.8")],
}

ANCHO = 40  # caracteres que mide la barra del 70 %


def dibujar(anio):
    print(f"\n=== {anio} ===")
    for puesto, (nombre, valor) in enumerate(DATOS[anio], start=1):
        barra = "#" * round(float(valor) / 70 * ANCHO)
        print(f"{puesto}. {nombre:<24} {barra} {valor} %")


def main(args):
    if "--anio" in args:
        anio = int(args[args.index("--anio") + 1])
        if anio not in DATOS:
            print(f"No hay datos de {anio}: elige un año de 2019 a 2025.")
            return 1
        dibujar(anio)
        return 0
    pausa = 0 if "--sin-pausa" in args else 1.5
    for anio in DATOS:
        dibujar(anio)
        time.sleep(pausa)
    print("\nJavaScript, primero los siete años. ¿Y en 2026? La respuesta está en README.md.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
