# El botón que late, solo con CSS

Video de la serie **Web desde cero** del Laboratorio Ayemi y continuación de
[los tres pilares de la web](../w1-tres-pilares-web/), [la misma tarjeta con Tailwind CSS](../w2-tailwind-css/) y
[la misma tarjeta con modo oscuro](../w3-modo-oscuro/).

**¿Qué animarías tú en tu página?**

## El caso

El botón «Me gusta» de la tarjeta **late** (crece y vuelve, una vez por segundo) y **suelta un corazón** que sube y
se desvanece. La animación es solo CSS: **23 líneas**, sin una sola de JavaScript. El contador sigue siendo el
`contador.js` de los videos anteriores; la animación no lo necesita.

| Archivo | Qué tiene |
|---|---|
| [`index.html`](index.html) | La misma tarjeta de W1 a W3, sin cambios |
| [`estilos.css`](estilos.css) | Los estilos de W3 (con su modo oscuro) y, desde el renglón 56, la animación |
| [`contador.js`](contador.js) | El contador del botón, igual que en W3 |

| Pieza | Renglones | Líneas | Qué hace |
|---|---|---|---|
| El latido | 57 a 65 | 8 | `@keyframes latido` agranda el botón a `scale(1.15)` a la mitad de cada segundo |
| Los corazones | 67 a 82 | 15 | `::after` pone un corazón encima del botón y `@keyframes subir` lo sube 24 px mientras se desvanece |
| Movimiento reducido | 84 a 90 | (no cuenta) | Si tu sistema pide menos movimiento, la tarjeta se queda quieta |

## Córrelo

Abre `index.html` en tu navegador (doble clic). No necesita instalar nada.

Para entender cada línea, cambiarla y ver qué pasa, sigue [`comandos.md`](comandos.md).

## Programas y sitios

| Recurso | Enlace |
|---|---|
| Usar animaciones de CSS (MDN) | https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_animations/Using_CSS_animations |
| `@keyframes` (MDN) | https://developer.mozilla.org/en-US/docs/Web/CSS/@keyframes |
| `animation` (MDN) | https://developer.mozilla.org/en-US/docs/Web/CSS/animation |
| `::after` (MDN) | https://developer.mozilla.org/en-US/docs/Web/CSS/::after |
| `prefers-reduced-motion` (MDN) | https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion |
| Video anterior: los tres pilares de la web | [`../w1-tres-pilares-web/`](../w1-tres-pilares-web/) |

Datos verificados el 9 de diciembre de 2026 en MDN. Ayemi no tiene relación con Mozilla.

---
Código: MIT · Guía: CC BY-SA 4.0 · ¿Necesitas tu página o tu sistema a la medida? Lo construimos: https://ayemi.org/enlaces
