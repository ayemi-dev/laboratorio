# Python contra JavaScript: ¡pelea!

Pieza suelta del Laboratorio Ayemi. En el video, Python y JavaScript pelean por turnos como dos criaturas pixel, y cada
ataque es un dato real. Aquí están los cinco turnos con la fuente oficial de cada dato, para que no dependas de nuestra
palabra, y dos programas de una línea para que veas el último golpe en tu propia terminal.

**Spoiler:** termina en empate. No hay un lenguaje «mejor»: cada uno brilla en su terreno, y los dos ganan si los usas
bien.

## Los cinco turnos

| Turno | Python | JavaScript |
|---|---|---|
| 1 · Año | **1991**: la versión 0.9.0 se publicó en febrero de 1991 [1] | **1995**: llegó al navegador Netscape Navigator 2.0 en septiembre de 1995 [2] |
| 2 · Dónde corre | En **Linux, macOS y Windows** (y otras variantes de Unix) [3] | En el **navegador** y fuera de él, por ejemplo en **Node.js** [4] |
| 3 · Tipado | **Dinámico** [3] | **Dinámico** [5] |
| 4 · Fuerte en | **Ciencia y números** (entre otros usos: web, educación, escritorio) [6] | **Páginas web interactivas** (animaciones, botones, menús) [7] |
| 5 · Una línea | `print("¡Pelea!")` [8] | `console.log("¡Pelea!");` [9] |

### Qué quiere decir cada turno

- **Año.** Python es cuatro años más veterano. Su historia empezó en los Países Bajos, en el instituto CWI, y la primera
  versión pública (0.9.0) es de febrero de 1991. JavaScript apareció en septiembre de 1995 dentro de un navegador. Más
  años no es más fuerza: los dos siguen recibiendo versiones nuevas hoy.
- **Dónde corre.** Python se instala en tu computadora (Linux, macOS o Windows) y ahí corre tus programas. JavaScript
  nació para correr **dentro del navegador**, así que cualquier página web lo puede usar sin instalar nada; con Node.js
  también corre fuera del navegador, por ejemplo en servidores.
- **Tipado dinámico.** En los dos, una variable no se declara con un tipo fijo: el tipo lo tiene el valor y se revisa
  mientras el programa corre. Por eso en el video ese ataque «choca» y nadie pierde vida.
- **Fuerte en.** Python tiene una sección entera de usos «Scientific and Numeric» en su sitio oficial; JavaScript es el
  lenguaje con el que las páginas se vuelven interactivas. No son los únicos usos de cada uno: son su golpe más fuerte.
- **Una línea.** `print` en Python y `console.log` en JavaScript hacen lo mismo aquí: escriben un texto en la terminal.
  Los dos programas de esta carpeta imprimen exactamente `¡Pelea!`. Los pasos están en [`comandos.md`](comandos.md).

Los puntos de vida del video son del juego: no miden nada. El empate es la idea: el mejor lenguaje es el que le queda a
tu proyecto.

## ¿En qué equipo estás?

Si vas a hacer páginas web, JavaScript ya vive en tu navegador. Si te llaman los datos, la ciencia o automatizar tareas
en tu computadora, Python es una puerta muy amable. Y si te animas, aprende los dos: la línea del turno 5 ya la sabes en
ambos.

## Fuentes (verificadas el 22 de diciembre de 2026)

1. Historial de versiones de Python, `Misc/HISTORY` en el repositorio oficial: «Release 0.9.0 (February 1991)».
   https://github.com/python/cpython/blob/main/Misc/HISTORY · Y la historia del software en la documentación (Python
   3.15.3): https://docs.python.org/3/license.html
2. MDN Web Docs, glosario «JavaScript» (modificada el 28 jul 2026): «JavaScript soon came to Netscape Navigator 2.0 in
   September 1995.» https://developer.mozilla.org/en-US/docs/Glossary/JavaScript
3. Preguntas generales de Python (documentación 3.15.3, actualizada el 21 dic 2026): «dynamic typing» y «it runs on
   many Unix variants including Linux and macOS, and on Windows.» https://docs.python.org/3/faq/general.html
4. MDN Web Docs, JavaScript (modificada el 28 oct 2026): «many non-browser environments also use it, such as
   Node.js». https://developer.mozilla.org/en-US/docs/Web/JavaScript
5. MDN Web Docs, estructuras de datos (modificada el 8 jul 2025): «JavaScript is a dynamic language with dynamic
   types.» https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Data_structures
6. python.org, aplicaciones de Python: sección «Scientific and Numeric». https://www.python.org/about/apps/
7. MDN Web Docs, introducción a JavaScript (modificada el 8 jul 2026): «used to make webpages interactive».
   https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Introduction
8. Documentación de Python, `print()`: «Print objects to the text stream file».
   https://docs.python.org/3/library/functions.html#print
9. MDN Web Docs, `console.log()` (modificada el 4 jul 2025): «outputs a message to the console».
   https://developer.mozilla.org/en-US/docs/Web/API/console/log_static

Ayemi no tiene relación con la Python Software Foundation, Mozilla, la OpenJS Foundation ni Ecma International.
