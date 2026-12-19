# La tarjeta de vidrio, solo con CSS

Video de la serie **Web desde cero** del Laboratorio Ayemi y continuación de
[la misma tarjeta con modo oscuro](../w3-modo-oscuro/) y [el botón que late](../w5-animacion-css/).

**¿Qué le pondrías de vidrio a tu página?**

## El caso

La tarjeta «Me gusta» de los videos anteriores ahora es de **vidrio esmerilado**: dos manchas de color pasan por
detrás y, a través de la tarjeta, se ven desenfocadas. El vidrio son **4 líneas de CSS** dentro de la regla `.tarjeta`.
El texto se sigue leyendo: en la captura del video, su contraste nunca bajó de **8.0:1** (WCAG 2.2 pide 4.5:1).

| Archivo | Qué tiene |
|---|---|
| [`index.html`](index.html) | La misma tarjeta de W1 a W5; solo cambia el título de la pestaña |
| [`estilos.css`](estilos.css) | Los estilos de W3 (con su modo oscuro) y, desde el renglón 56, el fondo que se mueve y el vidrio |
| [`contador.js`](contador.js) | El contador del botón, igual que en W3 |

| Pieza | Renglones | Líneas | Qué hace |
|---|---|---|---|
| El escenario | 56 a 87 | (no cuenta) | Dos manchas redondas, azul y verde, que van y vuelven detrás de la tarjeta con `@keyframes flotar` |
| **El vidrio** | 89 a 95 | **4** | Fondo blanco al 40 %, `backdrop-filter: blur(12px)`, borde de luz y sombra suave |
| El vidrio oscuro | 97 a 103 | (no cuenta) | En modo oscuro, el vidrio es oscuro para que el texto claro se lea |
| Movimiento reducido | 105 a 111 | (no cuenta) | Si tu sistema pide menos movimiento, las manchas se quedan quietas |

## Córrelo

Abre `index.html` en tu navegador (doble clic). No necesita instalar nada.

Para entender cada línea, cambiarla y ver qué pasa, sigue [`comandos.md`](comandos.md).

**Compatibilidad:** `backdrop-filter` funciona en los navegadores actuales desde septiembre de 2024 (MDN, Baseline
2024). En equipos o navegadores viejos puede no verse el desenfoque: la tarjeta queda semitransparente y el texto se
sigue leyendo.

## Programas y sitios

| Recurso | Enlace |
|---|---|
| `backdrop-filter` (MDN) | https://developer.mozilla.org/en-US/docs/Web/CSS/backdrop-filter |
| `blur()` (MDN) | https://developer.mozilla.org/en-US/docs/Web/CSS/filter-function/blur |
| `rgb()` con transparencia (MDN) | https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/rgb |
| `border` (MDN) | https://developer.mozilla.org/en-US/docs/Web/CSS/border |
| `box-shadow` (MDN) | https://developer.mozilla.org/en-US/docs/Web/CSS/box-shadow |
| Contraste mínimo, WCAG 2.2 (W3C) | https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html |
| `prefers-reduced-motion` (MDN) | https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion |
| Video anterior: el botón que late | [`../w5-animacion-css/`](../w5-animacion-css/) |

Datos verificados el 19 de diciembre de 2026 en MDN y en el W3C. Ayemi no tiene relación con Mozilla ni con el W3C.

---
Código: MIT · Guía: CC BY-SA 4.0 · ¿Necesitas tu página o tu sistema a la medida? Lo construimos: https://ayemi.org/enlaces
