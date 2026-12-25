"""Abre un sobre de lenguajes en tu terminal.

Cada carta trae tres datos reales de la Encuesta de Desarrolladores de Stack Overflow 2026
(resultados publicados el 6 de octubre de 2026; pestaña «All Respondents», n = 14,099):

- USO: porcentaje que dijo haber programado a fondo con ese lenguaje el último año.
- ADMIRADO: de quienes lo usaron, porcentaje que quiere seguir usándolo.
- DESEADO: porcentaje que quiere usarlo el próximo año.

La rareza es del juego: sale del USO (50 % o más: COMÚN; de 20 a 49.9 %: RARA; menos de 20 %:
ÉPICA). La carta más admirada del sobre, además, es LEGENDARIA.

Uso:
    python sobre.py            abre un sobre y te sale una carta al azar
    python sobre.py --todas    muestra las cinco cartas
"""
import random
import sys

FUENTE = "Stack Overflow 2026 · 6 oct 2026"

CARTAS = [
    {"nombre": "JavaScript", "uso": 62.0, "admirado": 42.0, "deseado": 27.8},
    {"nombre": "Python", "uso": 58.0, "admirado": 50.6, "deseado": 33.4},
    {"nombre": "C", "uso": 21.8, "admirado": 45.9, "deseado": 14.2},
    {"nombre": "Go", "uso": 16.5, "admirado": 49.5, "deseado": 17.7},
    {"nombre": "Rust", "uso": 18.0, "admirado": 67.4, "deseado": 26.3},
]

ANCHO = 40


def rareza(carta: dict) -> str:
    """La rareza del juego: por USO, y LEGENDARIA para la más admirada del sobre."""
    if carta["admirado"] == max(c["admirado"] for c in CARTAS):
        return "LEGENDARIA"
    if carta["uso"] >= 50:
        return "COMÚN"
    if carta["uso"] >= 20:
        return "RARA"
    return "ÉPICA"


def renglon(texto: str = "") -> str:
    return "│ " + texto.ljust(ANCHO - 4) + " │"


def barra(valor: float) -> str:
    llenos = round(valor / 100 * 16)
    return "█" * llenos + "░" * (16 - llenos)


def dibujar(carta: dict) -> str:
    partes = ["┌" + "─" * (ANCHO - 2) + "┐"]
    partes.append(renglon(carta["nombre"].upper()))
    partes.append(renglon("★ " + rareza(carta)))
    partes.append(renglon())
    for etiqueta, clave in (("USO", "uso"), ("ADMIRADO", "admirado"), ("DESEADO", "deseado")):
        valor = carta[clave]
        partes.append(renglon(f"{etiqueta:<9}{barra(valor)} {valor:4.1f} %"))
    partes.append(renglon())
    partes.append(renglon(FUENTE))
    partes.append("└" + "─" * (ANCHO - 2) + "┘")
    return "\n".join(partes)


def main() -> None:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    if "--todas" in sys.argv[1:]:
        print("\n\n".join(dibujar(c) for c in CARTAS))
        return
    carta = random.choice(CARTAS)
    print("Abriendo tu sobre de lenguajes...\n")
    print(dibujar(carta))
    print("\n¿Qué carta te salió a ti? Cuéntanos en los comentarios.")


if __name__ == "__main__":
    main()
