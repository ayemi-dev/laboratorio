# Escape room de JavaScript: tres candados, tres acertijos reales

Un cuarto cerrado, una puerta con tres candados y treinta segundos. Cada candado se abre con una combinación, y la
combinación es **lo que responde JavaScript** a un acertijo grabado en la pared. No hay trampa: los tres resultados
salen de correr el código en Node, y los tres están explicados en la documentación de MDN.

| Candado | El acertijo | La combinación (lo que responde Node) | Por qué |
|---|---|---|---|
| **1** | `typeof null` | `'object'` | Así es desde la primera versión de JavaScript |
| **2** | `0.1 + 0.2` | `0.30000000000000004` | Los números se guardan en binario y se redondean |
| **3** | `[] + []` | `''` (un texto vacío) | Cada arreglo vacío se vuelve texto vacío y se juntan |

Todo corre en tu computadora, sin internet y sin cuentas. Los pasos, uno por línea, están en
[`comandos.md`](comandos.md).

## Lo que necesitas

- **Node.js** instalado. Revisa con `node --version`.
- Una carpeta con [`candados.js`](candados.js) y [`comprobar.js`](comprobar.js).

## El cuarto, en corto

```bash
node candados.js
```

Imprime las tres combinaciones, una por renglón:

```text
'object'
0.30000000000000004
''
```

Las comillas simples dicen que el resultado es **texto**; el número va sin comillas. Es la misma forma en que responde
la consola interactiva de Node (la que se abre al escribir `node` solo).

¿Quieres comprobar el cuarto completo? Desde la misma carpeta:

```bash
node comprobar.js
```

Corre `candados.js`, revisa las tres combinaciones, dice de qué tipo es cada una y termina con
`OK: tres candados abiertos. Saliste del cuarto.`

## Cómo se abre cada candado

**Candado 1 · `typeof null`.** `typeof` te dice el tipo de un valor. Con `null` («nada») uno esperaría `'null'`, pero
responde `'object'`. MDN lo explica: en la primera versión de JavaScript, cada valor llevaba una etiqueta de tipo, la de
los objetos era `0` y `null` se representaba como un puntero nulo, también `0`. Y así se quedó desde entonces.

**Candado 2 · `0.1 + 0.2`.** En JavaScript, los números son de doble precisión en binario (el formato IEEE 754).
`0.1` y `0.2` no se pueden guardar exactos en binario, así que la suma se redondea y da `0.30000000000000004`. Por eso
`0.1 + 0.2 === 0.3` da `false`. Para comparar decimales, revisa que la diferencia sea muy pequeña:
`Math.abs(0.1 + 0.2 - 0.3) < Number.EPSILON` da `true`.

**Candado 3 · `[] + []`.** El operador `+` primero convierte los dos lados a valores primitivos. Un arreglo vacío se
convierte en texto vacío (`[].toString()` da `''`). Si un lado es texto, `+` junta los dos textos: `'' + ''` da `''`.
La combinación del último candado es… nada.

## Para tomar en cuenta

- **No es un error de tu computadora:** así funciona el lenguaje, y lo documenta MDN. Puedes pegar los tres acertijos
  en la consola del navegador (F12, pestaña «Console»).
- En la consola del navegador los textos salen con comillas dobles (`"object"`); en Node, con simples. Es el mismo
  resultado.
- ¿Cuál candado te atoró? Cuéntanos en los comentarios del video.

---
Datos verificados el 24 de diciembre de 2026 en MDN Web Docs (developer.mozilla.org): `typeof` y el operador de suma
(actualizadas el 23/11/2026), `Number` (23/11/2026), `Number.EPSILON` (26/10/2026) y «JavaScript data types and data
structures» (08/07/2025). Ayemi no tiene relación con Mozilla ni con la OpenJS Foundation. Video de la serie Web desde
cero. Guía: CC BY-SA 4.0.
