# Un juego de la serpiente en 78 líneas (HTML y JavaScript)

Video de la serie **Web desde cero** del Laboratorio Ayemi, en formato de construcción sin voz: arriba el código se
escribe solo y abajo el juego cobra vida pieza por pieza, hasta que una IA simple lo juega sola. Si te gustó la
[trivia de HTML y CSS](../y2-trivia-racha-html/), este es el siguiente paso: que la página se mueva.

## Juégalo

Descarga [`serpiente.html`](serpiente.html) y ábrelo con doble clic en tu navegador. No necesita internet, programas
ni librerías: es un solo archivo con HTML y JavaScript.

- Al abrirlo, **la IA juega sola** (como el modo de demostración de las máquinas de antes).
- Toca cualquier **flecha del teclado** y tomas el control.
- Si chocas con la pared o contigo, la página se recarga y vuelve a empezar.

Probado en Google Chrome el 21 de diciembre de 2026.

## Las seis piezas

El archivo está dividido en seis partes, en el mismo orden en que aparecen en el video:

| # | Pieza | Qué hace |
|---|---|---|
| 1 | Tablero | Toma el `<canvas>`, pide su contexto 2D y pinta 20 × 20 celdas de 20 px en dos tonos |
| 2 | Serpiente | La serpiente es una lista de celdas: la primera es la cabeza |
| 3 | Comida | Una celda roja; cuando la comes, aparece otra en una celda libre al azar |
| 4 | Movimiento | Cada 100 ms la cabeza avanza una celda; si no comiste, la cola se recorta |
| 5 | Puntaje | Los puntos son lo que creció la serpiente: su largo menos 3 |
| 6 | IA simple | De las cuatro direcciones, elige la que no choca y queda más cerca de la comida |

Cada pieza se explica, línea por línea, en [`comandos.md`](comandos.md), con tres retos para modificarlo.

## Archivos

| Archivo | Para qué |
|---|---|
| [`serpiente.html`](serpiente.html) | El juego completo: 78 líneas |
| [`comandos.md`](comandos.md) | Cómo funciona cada pieza y tres retos de cinco minutos |

## Programas y sitios

| Recurso | Enlace |
|---|---|
| Tutorial de Canvas | https://developer.mozilla.org/es/docs/Web/API/Canvas_API/Tutorial |
| `getContext()` | https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/getContext |
| `fillRect()` | https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/fillRect |
| `fillText()` | https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/fillText |
| `setInterval()` | https://developer.mozilla.org/en-US/docs/Web/API/Window/setInterval |
| Valores de `KeyboardEvent.key` | https://developer.mozilla.org/en-US/docs/Web/API/UI_Events/Keyboard_event_key_values |
| `Math.random()` | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/random |
| Video anterior de esta serie | [`../y2-trivia-racha-html/`](../y2-trivia-racha-html/) |

Verificado el 21 de diciembre de 2026 en MDN Web Docs. Ayemi no tiene relación con Mozilla. La serie Web desde cero
sigue en nuestro canal.

---
Guía: CC BY-SA 4.0 · ¿Necesitas algo más específico? Lo construimos: https://ayemi.org/enlaces
