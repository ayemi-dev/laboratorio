# Una nave que esquiva meteoritos en 99 líneas (HTML y JavaScript)

Video de la serie **Web desde cero** del Laboratorio Ayemi, en formato de construcción sin voz: arriba el código se
escribe solo y abajo el juego cobra vida por etapas, hasta que la nave esquiva sola a velocidad máxima. Es el tercer
juego de la serie, después del [juego de la serpiente](../y4-serpiente-30-segundos/) y del
[juego de romper ladrillos](../z2-ladrillos-desde-cero/): mismo método, otro juego.

## Juégalo

Descarga [`meteoritos.html`](meteoritos.html) y ábrelo con doble clic en tu navegador. No necesita internet, programas
ni librerías: es un solo archivo con HTML y JavaScript.

- Al abrirlo, **juega solo**: la nave mira hacia adelante y esquiva los meteoritos.
- Mueve el **mouse** sobre el juego y la nave es tuya. (Está pensado para computadora: en el celular se ve jugar
  solo.)
- Cada meteorito que sale por abajo sin tocarte suma uno en «Esquivados».
- Cada 20 esquivados sube la velocidad: ×2 y luego ×3, el máximo. Las estrellas también se aceleran.
- Si un meteorito te pega, la nave estalla en chispas, el contador vuelve a 0 y la nave regresa en poco más de un
  segundo.

Probado en Google Chrome el 23 de diciembre de 2026.

## Las ocho etapas

El archivo está dividido en partes, en el mismo orden en que aparecen en el video. Cortado al final de cualquiera de
ellas (y cerrado con `</script>`), el archivo ya corre:

| # | Etapa | Líneas | Qué hace |
|---|---|---|---|
| 0 | Lienzo | 1 a 6 | Un `<canvas>` de 400 × 400 en una página oscura |
| 1 | Cielo | 7 a 26 | Pide el contexto 2D, prepara las capas de dibujo y las reglas, y mueve 120 estrellas en tres capas a tres velocidades |
| 2 | Nave | 27 a 37 | La nave con su llama; sigue al puntero (`pointermove`) |
| 3 | Meteoritos | 38 a 52 | Uno nuevo cada 20 pasos, cada uno con su tamaño y su velocidad |
| 4 | Choque | 53 a 70 | Si un meteorito toca la nave, estalla en 99 chispas y la nave vuelve a entrar desde abajo |
| 5 | Puntaje | 71 a 78 | Cuenta los meteoritos esquivados y lo escribe en el lienzo |
| 6 | Velocidad | 79 a 82 | Cada 20 esquivados todo va más rápido, hasta ×3 |
| 7 | Piloto | 83 a 99 | La nave prueba 25 lugares, mira 39 pasos adelante y va al más seguro |

Cada etapa se explica en [`comandos.md`](comandos.md), con tres retos para modificarlo.

## Archivos

| Archivo | Para qué |
|---|---|
| [`meteoritos.html`](meteoritos.html) | El juego completo: 99 líneas |
| [`comandos.md`](comandos.md) | Cómo funciona cada etapa y tres retos de cinco minutos |

## Programas y sitios

| Recurso | Enlace |
|---|---|
| Tutorial de Canvas | https://developer.mozilla.org/es/docs/Web/API/Canvas_API/Tutorial |
| `fillRect()` | https://developer.mozilla.org/es/docs/Web/API/CanvasRenderingContext2D/fillRect |
| `fillText()` | https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/fillText |
| `setInterval()` | https://developer.mozilla.org/es/docs/Web/API/Window/setInterval |
| Evento `pointermove` | https://developer.mozilla.org/en-US/docs/Web/API/Element/pointermove_event |
| `clientX` | https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/clientX |
| `Math.random()` | https://developer.mozilla.org/es/docs/Web/JavaScript/Reference/Global_Objects/Math/random |
| `Math.hypot()` | https://developer.mozilla.org/es/docs/Web/JavaScript/Reference/Global_Objects/Math/hypot |
| `findIndex()` | https://developer.mozilla.org/es/docs/Web/JavaScript/Reference/Global_Objects/Array/findIndex |
| `filter()` | https://developer.mozilla.org/es/docs/Web/JavaScript/Reference/Global_Objects/Array/filter |
| Operador resto (`%`) | https://developer.mozilla.org/es/docs/Web/JavaScript/Reference/Operators/Remainder |
| Videos anteriores de esta serie | [`../y4-serpiente-30-segundos/`](../y4-serpiente-30-segundos/) · [`../z2-ladrillos-desde-cero/`](../z2-ladrillos-desde-cero/) |

Verificado el 23 de diciembre de 2026 en MDN Web Docs. Ayemi no tiene relación con Mozilla. La serie Web desde cero
sigue en nuestro canal.

---
Guía: CC BY-SA 4.0 · ¿Necesitas algo más específico? Lo construimos: https://ayemi.org/enlaces
