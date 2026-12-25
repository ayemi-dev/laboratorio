# Un clic, toda la cadena: captura, objetivo y burbujeo

Video de la serie **Web desde cero** del Laboratorio Ayemi, en formato de reacción en cadena sin voz: una torre-máquina
de fichas de dominó, canicas, rampas, poleas y burbujas donde cada piso es un paso real de un clic en el navegador. La
máquina es una animación hecha con código y física simulada; **el orden es el real**, y lo puedes comprobar tú con
[`cadena.html`](cadena.html).

## Pruébalo

Descarga [`cadena.html`](cadena.html), ábrelo con doble clic en tu navegador y da clic en el botón. No necesita
internet, programas ni librerías: es un solo archivo con HTML y JavaScript.

La lista te dice, en orden, por dónde pasó el evento:

```text
1. captura · window
2. captura · document
3. captura · html
4. captura · body
5. objetivo · button
6. objetivo · button
7. burbujeo · body
8. burbujeo · html
9. burbujeo · document
10. burbujeo · window
```

y el foco «● evento manejado» se enciende. Probado en Google Chrome 159 el 24 de diciembre de 2026.

## Las tres fases

Cuando das clic en el botón, el evento **no se queda en el botón**:

| Fase | `eventPhase` | Qué pasa | En la máquina |
|---|---|---|---|
| Captura | 1 | **Baja** desde `window`, luego `document`, luego `html`, hasta el padre del botón | Carril izquierdo, de arriba abajo |
| Objetivo | 2 | **Llega** al elemento que tocaste: el `button` | El botón rojo gigante |
| Burbujeo | 3 | **Sube** de regreso por los mismos nodos, en orden inverso, hasta `window` | Carril derecho, de abajo arriba, en burbujas |

Con `addEventListener('click', f, true)` escuchas **de bajada** (captura). Sin el `true` (vale `false` si no lo
pones), escuchas **de subida** (burbujeo), que es lo normal. En el objetivo se llaman las dos escuchas del botón; por eso
la lista tiene **10 renglones**: 4 de bajada, 2 en el botón y 4 de subida.

`click` burbujea, pero **no todos** los eventos lo hacen: `focus`, por ejemplo, no burbujea (el evento `focusin`, que
llega después, sí).

Cómo está hecho, renglón por renglón, y tres retos: [`comandos.md`](comandos.md).

## Archivos

| Archivo | Para qué |
|---|---|
| [`cadena.html`](cadena.html) | La página de prueba: un botón, 12 escuchas (10 que anotan, una que vacía la lista y otra que enciende el foco) y la lista (64 líneas) |
| [`comandos.md`](comandos.md) | Cómo funciona y tres retos de cinco minutos |

## Documentación

| Recurso | Enlace |
|---|---|
| `addEventListener()` | https://developer.mozilla.org/es/docs/Web/API/EventTarget/addEventListener |
| `addEventListener()` (en inglés, más completa) | https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener |
| `Event.eventPhase` | https://developer.mozilla.org/en-US/docs/Web/API/Event/eventPhase |
| Burbujeo de eventos (Aprende desarrollo web) | https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Event_bubbling |
| Evento `focus` | https://developer.mozilla.org/en-US/docs/Web/API/Element/focus_event |
| DOM Standard: despacho de eventos | https://dom.spec.whatwg.org/#dispatching-events |

Verificado el 24 de diciembre de 2026 en MDN Web Docs y en el DOM Standard de WHATWG. Ayemi no tiene relación con
Mozilla ni con WHATWG. La serie Web desde cero sigue en nuestro canal.

---
Guía: CC BY-SA 4.0 · ¿Necesitas algo más específico? Lo construimos: https://ayemi.org/enlaces
