# Comandos · 4 mentiras sobre programar

Dos comandos para comprobar con tus propios ojos el mito 1 (las matemáticas) y el mito 4 (el inglés). Ninguno cambia
nada en tu computadora: solo calculan y muestran.

Funcionan igual en **Git Bash** (Windows) y en la **Terminal** de Mac y Linux, si tienes Python instalado. Cada comando
va en su propia línea: cópialo y pégalo tal cual. En algunas computadoras con Windows el comando se llama `py` en vez de
`python`; en Mac y Linux puede llamarse `python3`.

## Sin instalar nada: en Google Colab

¿No tienes Python? Abre https://colab.research.google.com, crea un cuaderno nuevo y escribe en una celda solo lo que va
entre las comillas de cada comando (por ejemplo, `print(2 + 3 * 4)`). Pulsa el botón de ejecutar de la celda. Colab es
gratis y corre en el navegador, con límites de uso que pueden variar.

## 1. Python como calculadora (mito 1)

```bash
python -c "print(2 + 3 * 4)"
```

Debe mostrar:

```text
14
```

Primero multiplica (3 × 4 = 12) y luego suma (2 + 12 = 14), como en la escuela. Es lo que enseña la primera lección
práctica del tutorial oficial, «Usando Python como una calculadora»: los operadores `+`, `-`, `*` y `/`, y paréntesis
para agrupar. Prueba con paréntesis:

```bash
python -c "print((2 + 3) * 4)"
```

Debe mostrar `20`.

## 2. Las palabras en inglés de Python (mito 4)

¿Cuántas palabras clave tiene Python?

```bash
python -c "import keyword; print(len(keyword.kwlist))"
```

En Python 3.12 debe mostrar `35`. ¿Cuáles son?

```bash
python -c "import keyword; print(keyword.kwlist)"
```

Verás `if`, `for`, `while`, `def`, `return` y las demás: son palabras en inglés y se escriben tal cual. Esa es la parte
**real** del mito 4. La parte **falsa**: para aprender a usarlas, la documentación de Python tiene versión en español
(https://docs.python.org/es/3/) y MDN también (https://developer.mozilla.org/es/docs/Learn_web_development).

## Practica en cinco minutos

1. Calcula cuántos minutos tiene una semana: `python -c "print(7 * 24 * 60)"` (debe dar 10080).
2. Busca en la lista del paso 2 las palabras `True` y `False`: ¿qué crees que significan? Compruébalo en el tutorial en
   español.
3. Cambia `print(2 + 3 * 4)` por una cuenta tuya y predice el resultado antes de pulsar Enter.

## Avisos

- Si ves `command not found` o `no se reconoce`, prueba con `py` o con `python3`, o usa Colab.
- El número de palabras clave puede cambiar entre versiones de Python; la lista oficial está en
  https://docs.python.org/3/reference/lexical_analysis.html#keywords (en Python 3.15.3 también son 35).

---
Comandos probados el 21 de diciembre de 2026 con Python 3.12.4. Datos verificados ese día en la documentación oficial
de Python (3.15.3), Google Colab y MDN. Ayemi no tiene relación con Google, Mozilla ni la Python Software Foundation.
Guía: CC BY-SA 4.0.
