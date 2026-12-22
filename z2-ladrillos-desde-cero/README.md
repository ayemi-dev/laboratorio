# Un juego de romper ladrillos en 89 líneas (HTML y JavaScript)

Video de la serie **Web desde cero** del Laboratorio Ayemi, en formato de construcción sin voz: arriba el código se
escribe solo y abajo el juego cobra vida por etapas, hasta que gana el nivel y juega solo. Es la secuela del
[juego de la serpiente](../y4-serpiente-30-segundos/): mismo método, otro juego.

## Juégalo

Descarga [`ladrillos.html`](ladrillos.html) y ábrelo con doble clic en tu navegador. No necesita internet, programas
ni librerías: es un solo archivo con HTML y JavaScript.

- Al abrirlo, **juega solo**: la paleta sigue a la pelota.
- Mueve el **mouse** sobre el juego y la paleta es tuya. (Está pensado para computadora: en el celular se ve jugar
  solo.)
- Rompe los 24 ladrillos y ganas el nivel: chispas, «¡Nivel 2!» y un muro nuevo.
- Si la pelota se te escapa, vuelve a aparecer un poco arriba de la paleta, todavía bajando.

Probado en Google Chrome el 22 de diciembre de 2026.

## Las ocho etapas

El archivo está dividido en partes, en el mismo orden en que aparecen en el video. Cortado al final de cualquiera de
ellas (y cerrado con `</script>`), el archivo ya corre:

| # | Etapa | Líneas | Qué hace |
|---|---|---|---|
| 0 | Lienzo | 1 a 6 | Un `<canvas>` de 400 × 400 en una página oscura |
| 1 | Muro | 7 a 26 | Pide el contexto 2D, prepara las capas de dibujo y arma 4 filas de 6 ladrillos de colores |
| 2 | Paleta | 27 a 31 | La paleta blanca; sigue al puntero (`pointermove`) |
| 3 | Pelota | 32 a 35 | Una posición (`x`, `y`) y una velocidad (`vx`, `vy`) |
| 4 | Rebote | 36 a 54 | Cada 16 ms la pelota avanza y rebota en paredes, paleta y ladrillos |
| 5 | Puntaje | 55 a 63 | 10 puntos por ladrillo, escritos en el lienzo |
| 6 | Nivel ganado | 64 a 84 | Chispas en cada ladrillo roto; con el muro vacío, explosión, «¡Nivel 2!» y muro nuevo |
| 7 | Piloto | 85 a 89 | La paleta va sola bajo la pelota |

Cada etapa se explica, línea por línea, en [`comandos.md`](comandos.md), con tres retos para modificarlo.

## Archivos

| Archivo | Para qué |
|---|---|
| [`ladrillos.html`](ladrillos.html) | El juego completo: 89 líneas |
| [`comandos.md`](comandos.md) | Cómo funciona cada etapa y tres retos de cinco minutos |

## Programas y sitios

| Recurso | Enlace |
|---|---|
| Tutorial de Canvas | https://developer.mozilla.org/es/docs/Web/API/Canvas_API/Tutorial |
| Tutorial de MDN para hacer un juego así, paso a paso | https://developer.mozilla.org/es/docs/Games/Tutorials/2D_Breakout_game_pure_JavaScript |
| `fillRect()` | https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/fillRect |
| `fillText()` | https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/fillText |
| `setInterval()` | https://developer.mozilla.org/es/docs/Web/API/Window/setInterval |
| Evento `pointermove` | https://developer.mozilla.org/en-US/docs/Web/API/Element/pointermove_event |
| `clientX` | https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/clientX |
| `findIndex()` | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/findIndex |
| `splice()` | https://developer.mozilla.org/es/docs/Web/JavaScript/Reference/Global_Objects/Array/splice |
| `Math.random()` | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/random |
| Video anterior de esta serie | [`../y4-serpiente-30-segundos/`](../y4-serpiente-30-segundos/) |

Verificado el 22 de diciembre de 2026 en MDN Web Docs. Ayemi no tiene relación con Mozilla. La serie Web desde cero
sigue en nuestro canal.

---
Guía: CC BY-SA 4.0 · ¿Necesitas algo más específico? Lo construimos: https://ayemi.org/enlaces
