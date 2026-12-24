"""El primer bug era real (Laboratorio Ayemi, v10-comic-primer-bug).

Imprime la entrada de la bitácora de la Harvard Mark II del 9 de septiembre de 1947,
con su fuente, y una simulación para «cazar el bug»: un panel de relés con uno trabado
y una búsqueda por mitades que lo encuentra en pocas pruebas. La simulación es un
ejercicio: no reproduce el cableado real de la Mark II.

Uso:
    python bitacora.py             # la entrada de la bitácora y sus fuentes
    python bitacora.py --cazar     # caza el relé trabado (el 70, como en la bitácora)
    python bitacora.py --cazar 42  # esconde la polilla en otro relé, del 1 al 100

Solo usa la biblioteca estándar de Python 3.
"""

import sys

RELES = 100            # relés del panel de la simulación
RELE_DE_LA_BITACORA = 70

ENTRADA = [
    ("Fecha", "9 de septiembre de 1947"),
    ("Máquina", "Harvard Mark II"),
    ("15:45", "Relay #70 Panel F (moth) in relay."),
    ("Nota", "First actual case of bug being found."),
    ("En español", "Primer caso real de bug encontrado."),
]

FUENTES = [
    ("Computer History Museum",
     "https://www.computerhistory.org/tdih/september/9/"),
    ("Computer History Museum (foto de la bitácora)",
     "https://www.computerhistory.org/collections/catalog/102640477"),
    ("Smithsonian, Museo Nacional de Historia Estadounidense",
     "https://americanhistory.si.edu/collections/object/nmah_334663"),
]


def mostrar_bitacora():
    print("=" * 60)
    print("BITÁCORA · HARVARD MARK II")
    print("=" * 60)
    for campo, valor in ENTRADA:
        print(f"{campo:>11} | {valor}")
    print("-" * 60)
    print("La palabra «bug» ya se usaba para fallas técnicas desde el siglo XIX.")
    print("Lo nuevo fue que esta vez el bug era un insecto de verdad.")
    print("-" * 60)
    for nombre, enlace in FUENTES:
        print(f"Fuente: {nombre}")
        print(f"        {enlace}")


def funciona(desde, hasta, trabado):
    """Prueba un tramo de relés: funciona si el trabado no está en él."""
    return not desde <= trabado <= hasta


def cazar(trabado):
    print(f"Panel de {RELES} relés. Uno está trabado. Busquemos por mitades.")
    desde, hasta, pruebas = 1, RELES, 0
    while desde < hasta:
        mitad = (desde + hasta) // 2
        pruebas += 1
        if funciona(desde, mitad, trabado):
            print(f"Prueba {pruebas}: relés {desde:>3} a {mitad:>3}: bien. El bug está más adelante.")
            desde = mitad + 1
        else:
            print(f"Prueba {pruebas}: relés {desde:>3} a {mitad:>3}: FALLA. El bug está aquí.")
            hasta = mitad
    print(f"¡Encontrado! Relé {desde}, en {pruebas} pruebas en vez de {RELES}.")
    if desde == RELE_DE_LA_BITACORA:
        print("Como en la bitácora de 1947: relé 70... y una polilla adentro.")
    print("¿Cuál fue tu peor bug?")


def main(args):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    if "--cazar" in args:
        posicion = args.index("--cazar") + 1
        trabado = RELE_DE_LA_BITACORA
        if posicion < len(args):
            try:
                trabado = int(args[posicion])
            except ValueError:
                trabado = 0
        if not 1 <= trabado <= RELES:
            print(f"Esconde la polilla en un relé del 1 al {RELES}.")
            return 1
        cazar(trabado)
        return 0
    mostrar_bitacora()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
