# Comandos · Abre tu sobre en la terminal

En esta carpeta está `sobre.py`, un programa de Python que abre un sobre de lenguajes y te muestra una carta al azar con
sus tres estadísticas de la Encuesta de Desarrolladores de Stack Overflow 2026. No cambia nada en tu computadora: solo
imprime.

Funciona igual en **Git Bash** (Windows) y en la **Terminal** de Mac y Linux. Necesitas Python 3. Cada comando va en su
propia línea: cópialo y pégalo tal cual. En algunas computadoras con Windows el comando se llama `py` en vez de
`python`; en Mac y Linux puede llamarse `python3`.

## 1. Revisa que tengas Python

```bash
python --version
```

Debe responder con un número de versión (por ejemplo, `Python 3.13.13`). Si dice «command not found», instálalo desde
https://www.python.org/downloads/ y abre otra terminal.

## 2. Descarga el programa

Descarga [`sobre.py`](sobre.py) desde esta carpeta del repositorio y entra en la carpeta donde lo guardaste (por
ejemplo, Descargas):

```bash
cd ~/Downloads
```

Si tu carpeta se llama distinto, cambia `Downloads` por su nombre.

## 3. Abre un sobre

```bash
python sobre.py
```

Te sale una carta al azar. Por ejemplo:

```text
Abriendo tu sobre de lenguajes...

┌──────────────────────────────────────┐
│ RUST                                 │
│ ★ LEGENDARIA                         │
│                                      │
│ USO      ███░░░░░░░░░░░░░ 18.0 %     │
│ ADMIRADO ███████████░░░░░ 67.4 %     │
│ DESEADO  ████░░░░░░░░░░░░ 26.3 %     │
│                                      │
│ Stack Overflow 2026 · 6 oct 2026     │
└──────────────────────────────────────┘

¿Qué carta te salió a ti? Cuéntanos en los comentarios.
```

Vuelve a correrlo para abrir otro sobre: cada vez puede salir una carta distinta.

## 4. Mira las cinco cartas

```bash
python sobre.py --todas
```

Muestra JavaScript, Python, C, Go y Rust, una debajo de otra.

## Si ves signos raros en lugar de los bordes

Algunas terminales viejas de Windows no muestran bien los bordes `┌─┐` ni las barras `█░`. En Git Bash y en la Terminal
de Windows sí se ven. Si ves signos raros, usa Git Bash o corre antes:

```bash
export PYTHONIOENCODING=utf-8
```

## Juega con los datos

Abre `sobre.py` en tu editor: las cartas están en la lista `CARTAS`, al principio. Puedes agregar otro lenguaje con sus
números de https://survey.stackoverflow.co/2026/technology/data/languages y
https://survey.stackoverflow.co/2026/technology/data/da-language, y la rareza se calcula sola.
