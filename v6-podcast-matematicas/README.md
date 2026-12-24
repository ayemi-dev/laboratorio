# ¿Matemáticas para programar? Cuatro respuestas honestas

Guía del video **V6** del Laboratorio de Ayemi: un podcast nocturno a dos voces. Ella pregunta, Ayemi responde, y cada
respuesta trae un ejemplo de Python de una o tres líneas que puedes correr tú.

**La idea:** para empezar a programar no necesitas ser bueno en matemáticas. Sumar, restar y decidir «sí o no» alcanzan;
las cuentas difíciles las hace la computadora. Hay áreas (juegos, gráficos, inteligencia artificial) donde se usan más
matemáticas, y se aprenden cuando las necesitas.

## Las cuatro preguntas

| # | Pregunta | Respuesta corta | Ejemplo | Imprime |
|---|---|---|---|---|
| 1 | ¿Tengo que ser bueno en mate? | Para empezar, no. Sumar y restar alcanza. | `sumar.py` | `12` |
| 2 | ¿Y la lógica? | Es decidir sí o no, con `if`. | `decidir.py` | `Paraguas` |
| 3 | ¿Y si soy malo con las cuentas? | La computadora calcula; tú le das los pasos. | `contar.py` | `5050` |
| 4 | ¿Cuándo sí necesito más? | En juegos y gráficos. Se aprende cuando llega. | `distancia.py` | `5.0` |

### 1. Sumar alcanza (`sumar.py`)

```python
print(7 + 5)
```

Python funciona como calculadora: `+`, `-`, `*` y `/` hacen las cuentas y `print` muestra el resultado.

### 2. La lógica es decidir (`decidir.py`)

```python
lluvia = True
if lluvia:
    print("Paraguas")
```

`lluvia` guarda un «sí» (`True`). El `if` pregunta: si se cumple, corre lo que tiene sangría. Cambia `True` por `False`
y no imprime nada.

### 3. La computadora hace la cuenta larga (`contar.py`)

```python
print(sum(range(1, 101)))
```

`range(1, 101)` da los números del 1 al 100 (el 101 no entra) y `sum` los suma: `5050`. Tú escribes el paso; la
computadora hace las cien sumas.

### 4. Cuando sí llegan más matemáticas (`distancia.py`)

```python
import math
print(math.hypot(3, 4))
```

En un juego, ¿qué tan lejos está un personaje que se movió 3 a la derecha y 4 hacia arriba? `math.hypot` usa la fórmula
de la distancia y responde `5.0`. No tuviste que saberla de memoria: la aprendes el día que la necesitas, y Python ya la
trae.

## Pruébalo

Los pasos, uno por línea, están en [`comandos.md`](comandos.md). Todo corre en tu computadora, sin internet ni cuentas.
`comprobar.py` corre los cuatro ejemplos y termina con `OK: cuatro respuestas, cuatro ejemplos.`

## Fuentes

Verificado el 23 de diciembre de 2026 en la documentación oficial de Python (versión 3.15.3):

- Python como calculadora y el operador `**`: https://docs.python.org/3/tutorial/introduction.html
- `if` y `range`: https://docs.python.org/3/tutorial/controlflow.html
- `sum`: https://docs.python.org/3/library/functions.html#sum
- `math.hypot`: https://docs.python.org/3/library/math.html#math.hypot

Que no hace falta ser bueno en matemáticas para empezar es la opinión de Ayemi, no un dato. Ayemi no tiene relación con
la Python Software Foundation.
