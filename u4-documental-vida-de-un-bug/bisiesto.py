"""Vida de un bug: una función con un bug escondido.

La regla de los años bisiestos del calendario gregoriano tiene tres partes;
aquí solo hay una. Nadie la probó.

Pruébala con:
    python bisiesto.py
    python -m unittest -v prueba_bisiesto
"""


def es_bisiesto(anio: int) -> bool:
    """Devuelve True si el año tiene 29 de febrero."""
    return anio % 4 == 0  # la línea sin probar


if __name__ == "__main__":
    for anio in (2024, 2025, 1900, 2000):
        print(anio, "es bisiesto" if es_bisiesto(anio) else "no es bisiesto")
