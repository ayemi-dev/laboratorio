# Pura luz: los 8 efectos de luz de ayemi.org con su CSS real

Video de la serie **Web desde cero** del Laboratorio Ayemi, sin voz: grabamos [ayemi.org](https://ayemi.org) en Chrome y
juntamos sus efectos de luz en un video que se repite solo. Sigue a [la tarjeta por dentro](../u8-css-tarjeta-cristal-ayemi/):
aquella abría una tarjeta en capas; esta muestra toda la luz de la página.

**¿Te gusta el nuevo estilo?**

## Los efectos

Cada uno sale de unas cuantas líneas de CSS del código de ayemi.org (`src/styles/ayemi-luz.css`, commit `f772d3c`,
revisado el 24 de diciembre de 2026):

| # | Efecto | Dónde está en ayemi.org | El renglón que lo crea | Archivo y línea | MDN |
|---|---|---|---|---|---|
| 1 | **Aurora**: tres luces (cian, azul y cobre) que derivan despacio | La portada del inicio y la cabecera de proyectos | `animation: luz-deriva 26s var(--ay-curva-corriente) infinite alternate;` (las otras dos luces duran 32 y 38 s) | `ayemi-luz.css:67` (78 y 85) | [`@keyframes`](https://developer.mozilla.org/en-US/docs/Web/CSS/@keyframes) · [`radial-gradient()`](https://developer.mozilla.org/en-US/docs/Web/CSS/radial-gradient) |
| 2 | **Horizonte**: el arco de luz al pie de la portada | Inicio | `0 -24px 80px -16px color-mix(in oklab, var(--ay-acento) 45%, transparent);` | `ayemi-luz.css:114` | — |
| 3 | **Grano**: un ruido finísimo sobre todo el sitio | Todas las páginas | `opacity: 0.035;` sobre un SVG con `feTurbulence` | `ayemi-luz.css:32` y `:33` | [`feTurbulence`](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feTurbulence) |
| 4 | **Borde de luz que gira** | La barra de órdenes del inicio | `animation: luz-gira 6s linear infinite;` sobre un `conic-gradient` | `ayemi-luz.css:381` (y 372) | [`conic-gradient()`](https://developer.mozilla.org/en-US/docs/Web/CSS/gradient/conic-gradient) |
| 5 | **Cristal**: la barra de arriba desenfoca lo que pasa detrás | Todas las páginas | `backdrop-filter: blur(var(--ay-desenfoque)) saturate(1.4);` con `--ay-desenfoque: 20px;` | `ayemi-luz.css:123` · `ayemi-tokens.css:223` | [`backdrop-filter`](https://developer.mozilla.org/en-US/docs/Web/CSS/backdrop-filter) |
| 6 | **Foco**: la luz de la tarjeta sigue al puntero | Las tarjetas de proyectos | `480px circle at var(--mx, 50%) var(--my, 0%),` | `ayemi-luz.css:154` | [`radial-gradient()`](https://developer.mozilla.org/en-US/docs/Web/CSS/radial-gradient) |
| 7 | **Filo**: un anillo de 1 px que se enciende donde está el puntero | Las mismas tarjetas | `mask-composite: exclude;` sobre `260px circle at var(--mx, 50%) var(--my, 0%),` | `ayemi-luz.css:175` (y 164) | [`mask-composite`](https://developer.mozilla.org/en-US/docs/Web/CSS/mask-composite) |
| 8 | **Destello**: la luz que cruza el botón principal | Botones primarios | `transition: transform 800ms var(--ay-curva-revelado);` | `ayemi-luz.css:269` | — |

**La sorpresa:** la aurora y el grano no son video ni imágenes. La aurora son tres degradados radiales que se mueven
con `transform` («Son degradados radiales, no filtros: se mueven con transform y no cuestan», dice el comentario del
código) y el grano es un ruido SVG al 3.5 %. El JavaScript del foco solo pone dos variables, `--mx` y `--my`, con la
posición del puntero (`src/luz/EfectosLuz.jsx:39-40`); todo lo demás es CSS.

| Archivo | Qué tiene |
|---|---|
| [`luz.html`](luz.html) | Los ocho efectos con el CSS real de ayemi.org (los tokens ya con su valor) y tres casillas: aurora ×8, grano ×10 y quitar el desenfoque de la barra |
| [`comandos.md`](comandos.md) | Cómo abrirla y cómo encontrar cada efecto en ayemi.org con las herramientas de desarrollo de Chrome |

## Córrelo

Abre `luz.html` en tu navegador (doble clic). No necesita instalar nada. Pasa el puntero por la tarjeta y el botón, baja
la página y prueba las casillas.

**Compatibilidad:** `backdrop-filter` funciona en los navegadores actuales desde septiembre de 2024 (MDN, Baseline 2024);
en uno viejo la barra queda semitransparente y se sigue leyendo.

## Programas y sitios

| Recurso | Enlace |
|---|---|
| La página real | https://ayemi.org |
| Las tarjetas | https://ayemi.org/proyectos |
| `backdrop-filter` (MDN) | https://developer.mozilla.org/en-US/docs/Web/CSS/backdrop-filter |
| `@keyframes` (MDN) | https://developer.mozilla.org/en-US/docs/Web/CSS/@keyframes |
| `feTurbulence` (MDN) | https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feTurbulence |

Propiedades verificadas en MDN Web Docs el 24 de diciembre de 2026. Ayemi no tiene relación con Mozilla.

---

Laboratorio Ayemi · ayemi.org
