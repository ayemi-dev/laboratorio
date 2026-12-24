# Python en cinco saltos: print, variable, if, for y def (y el jefe de la sangría)

Cinco ideas de Python contadas como un nivel de plataformas. Cada plataforma es una línea de
[`saltos.py`](saltos.py), y lo que imprime es la moneda que sale al pisarla:

| Salto | La línea | Lo que hace | Lo que imprime |
|---|---|---|---|
| **1 · print** | `print("Hola, mundo")` | Muestra en pantalla lo que va entre paréntesis | `Hola, mundo` |
| **2 · variable** | `vidas = 3` | Guarda el valor `3` con el nombre `vidas` | nada: guardar no imprime |
| **3 · if** | `if vidas > 0:` | Corre lo que tiene sangría debajo solo si se cumple | `Sigues vivo` |
| **4 · for** | `for n in range(vidas):` | Repite lo que tiene sangría, una vez por cada valor | `0`, `1` y `2` |
| **5 · def** | `def saltar():` | Guarda un bloque con nombre; corre cuando lo llamas con `saltar()` | `¡Doble!` |

Y el **jefe final**: [`jefe.py`](jefe.py), donde la línea 3 no tiene sangría. Python ni siquiera empieza:
responde con `IndentationError`. Se vence con **cuatro espacios** al inicio de esa línea.

Todo corre en tu computadora, sin internet y sin cuentas. Los pasos, uno por línea, están en
[`comandos.md`](comandos.md).

## Lo que necesitas

- **Python 3** instalado. Revisa con `python --version` (en Mac y Linux puede llamarse `python3`).
- Una carpeta con [`saltos.py`](saltos.py), [`jefe.py`](jefe.py) y [`comprobar.py`](comprobar.py).
- Un editor de texto para corregir el jefe (el que uses: VS Code, el Bloc de notas, nano…).

## El nivel, en corto

```bash
python saltos.py
python jefe.py
```

El primero imprime seis renglones. El segundo falla a propósito. Abre `jefe.py`, pon cuatro espacios antes de
`print("¡Vencido!")`, guarda y córrelo otra vez.

¿Quieres ver el nivel completo de una vez? Desde la misma carpeta:

```bash
python comprobar.py
```

Corre `saltos.py`, revisa que imprima lo esperado, choca con `jefe.py`, prueba la corrección en una carpeta temporal
(sin tocar tus archivos) y termina con `OK: cinco saltos y jefe vencido.`

## Cómo funciona cada salto

**print.** `print()` escribe en pantalla lo que le pasas, separado por espacios y con un salto de línea al final. El
texto va entre comillas; un número o una variable, sin ellas.

**Variable.** El signo `=` guarda un valor con un nombre: `vidas = 3`. No imprime nada; desde ahí, `vidas` vale `3` en
el resto del programa.

**if.** `if vidas > 0:` pregunta algo. Si se cumple, corre las líneas de abajo **con sangría**; si no, se las salta.
Los dos puntos al final son obligatorios.

**for.** `for n in range(vidas):` repite las líneas con sangría una vez por cada valor. `range(3)` da `0`, `1` y `2`:
empieza en cero y el `3` no entra.

**def.** `def saltar():` guarda un bloque con nombre, pero **no lo corre**. Corre cuando lo llamas: `saltar()`.

**El jefe: la sangría.** En Python, los espacios al inicio de una línea dicen a qué bloque pertenece. Después de una
línea que termina en `:` (un `if`, un `for`, un `def`), la siguiente debe ir más adentro. Si no, Python se detiene
antes de correr nada y te dice en qué línea:

```text
  File "jefe.py", line 3
    print("¡Vencido!")
    ^^^^^
IndentationError: expected an indented block after 'if' statement on line 2
```

Traducido: «esperaba un bloque con sangría después del `if` de la línea 2». La guía de estilo de Python recomienda
**cuatro espacios** por nivel.

## Para tomar en cuenta

- **No mezcles tabuladores y espacios** en el mismo archivo: Python lo rechaza. La mayoría de los editores convierten
  el tabulador en cuatro espacios; revísalo en su configuración.
- **El mensaje puede cambiar un poco** entre versiones de Python; lo importante es la palabra `IndentationError` y el
  número de línea.
- Si `python` no existe en tu terminal, prueba `python3` (Mac y Linux) o `py` (Windows).
- ¿En qué salto te caíste tú? Cuéntanos en los comentarios del video.

---
Datos verificados el 23 de diciembre de 2026 en la documentación oficial de Python (docs.python.org, versión 3.15.3) y
en la guía de estilo PEP 8 (peps.python.org). Ayemi no tiene relación con la Python Software Foundation. Guía:
CC BY-SA 4.0.
