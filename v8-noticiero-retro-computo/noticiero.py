"""Noticiero del cómputo en tu terminal (Laboratorio Ayemi, v8-noticiero-retro-computo).

Cinco noticias de la historia del cómputo, en orden, con su fecha y su fuente oficial,
escritas en la terminal como un teletipo de noticiero. Las fechas y las citas en inglés
están en README.md, con el enlace de cada fuente.

Uso:
    python noticiero.py               # la emisión completa, letra por letra
    python noticiero.py --sin-pausa   # todo de una vez, sin esperar
    python noticiero.py --noticia 5   # una sola noticia (de 1 a 5)

Solo usa la biblioteca estándar de Python 3.
"""

import sys
import time

# Cada noticia: (fecha, titular, detalle, fuente, enlace). El video lee estos mismos textos.
NOTICIAS = [
    ("14 de febrero de 1946",
     "Nace ENIAC",
     "La Universidad de Pensilvania anuncia ENIAC, la primera computadora electrónica "
     "de propósito general. Ocupa un cuarto de 30 por 50 pies y pesa 30 toneladas.",
     "Universidad de Pensilvania",
     "https://www.seas.upenn.edu/about/history-heritage/eniac/"),
    ("1957",
     "Debuta Fortran",
     "IBM lanza Fortran, el «sistema traductor de fórmulas matemáticas», para la IBM 704. "
     "Se vuelve el primer estándar de lenguaje de computadora.",
     "IBM",
     "https://www.ibm.com/history/fortran"),
    ("Marzo de 1972",
     "Correo por ARPANET",
     "En BBN se escribe el programa básico para mandar y leer correo por ARPANET, "
     "y la arroba separa al usuario de la máquina: usuario@máquina.",
     "Internet Society y Computer History Museum",
     "https://www.internetsociety.org/internet/history-internet/brief-history-internet/"),
    ("21 de septiembre de 1983",
     "¡Celular aprobado!",
     "La FCC de Estados Unidos aprueba el DynaTAC 8000X de Motorola, "
     "el primer celular portátil comercial del mundo.",
     "Motorola Solutions",
     "https://www.motorolasolutions.com/en_us/about/history/explore-motorola-heritage/"
     "cell-phone-development.html"),
    ("Marzo de 1989",
     "Nace la web",
     "En el CERN se escribe la primera propuesta de la World Wide Web. "
     "El 30 de abril de 1993, el CERN libera su código sin regalías.",
     "CERN",
     "https://home.cern/science/computing/the-birth-of-the-web/short-history-web/"),
]

ANCHO = 64


def teletipo(texto, pausa):
    """Escribe el texto letra por letra, como un teletipo."""
    for letra in texto:
        sys.stdout.write(letra)
        sys.stdout.flush()
        if pausa:
            time.sleep(pausa)
    sys.stdout.write("\n")


def partir(texto, ancho=ANCHO):
    """Parte un texto en renglones de `ancho` caracteres o menos, por palabras."""
    renglones, actual = [], ""
    for palabra in texto.split():
        if actual and len(actual) + 1 + len(palabra) > ancho:
            renglones.append(actual)
            actual = palabra
        else:
            actual = f"{actual} {palabra}".strip()
    if actual:
        renglones.append(actual)
    return renglones


def emitir(numero, pausa):
    fecha, titular, detalle, fuente, enlace = NOTICIAS[numero - 1]
    print("=" * ANCHO)
    teletipo(f"NOTICIA {numero} DE {len(NOTICIAS)} · {fecha.upper()}", pausa)
    teletipo(f">> {titular.upper()}", pausa)
    for renglon in partir(detalle):
        teletipo(renglon, pausa)
    print(f"Fuente: {fuente}")
    print(enlace)


def main(args):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    if "--noticia" in args:
        try:
            numero = int(args[args.index("--noticia") + 1])
        except (IndexError, ValueError):
            numero = 0
        if not 1 <= numero <= len(NOTICIAS):
            print(f"Elige una noticia de 1 a {len(NOTICIAS)}.")
            return 1
        emitir(numero, 0)
        return 0
    pausa = 0 if "--sin-pausa" in args else 0.02
    teletipo("ÚLTIMA HORA: NACE LA WEB... pero antes, cuatro noticias que la hicieron posible.", pausa)
    for numero in range(1, len(NOTICIAS) + 1):
        emitir(numero, pausa)
        if pausa:
            time.sleep(1)
    print("=" * ANCHO)
    print("Fin de la emisión. ¿Qué noticia no sabías?")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
