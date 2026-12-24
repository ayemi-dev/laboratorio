"""Arma el fichero del taller en SQLite y corre las consultas de consultas.sql.

Uso, desde la carpeta donde están fichero.sql, consultas.sql y este archivo:

    python fichas.py

La base vive en memoria: cada corrida empieza igual y no deja archivos.
Cada resultado sale como una fila por renglón, con las columnas separadas por «|».
"""

import sqlite3
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent


def sentencias(texto: str) -> list[str]:
    """Parte un archivo .sql en sentencias completas, sin los comentarios de «--»."""
    lista, actual = [], ""
    for renglon in texto.splitlines():
        if renglon.strip().startswith("--") or not renglon.strip():
            continue
        actual += renglon + "\n"
        if sqlite3.complete_statement(actual):
            lista.append(actual.strip())
            actual = ""
    return lista


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    print(f"SQLite {sqlite3.sqlite_version}")

    base = sqlite3.connect(":memory:")
    base.executescript((AQUI / "fichero.sql").read_text(encoding="utf-8"))

    for sql in sentencias((AQUI / "consultas.sql").read_text(encoding="utf-8")):
        print(f"== {sql} ==")
        try:
            filas = base.execute(sql).fetchall()
        except sqlite3.Error as error:
            print(f"Error: {error}")
            continue
        for fila in filas:
            print("|".join(str(valor) for valor in fila))

    base.close()


if __name__ == "__main__":
    main()
