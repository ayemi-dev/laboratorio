# Rayos X a nuestra tarjeta: las 6 capas del cristal de ayemi.org

Video de la serie **Web desde cero** del Laboratorio Ayemi y continuación de
[la tarjeta de vidrio](../w6-efecto-vidrio/): aquella la hicimos desde cero; esta es **la tarjeta real** de
[ayemi.org/proyectos](https://ayemi.org/proyectos), vista por dentro.

**¿Qué efecto quieres que expliquemos?**

## El caso

Pasamos una tarjeta de proyecto de ayemi.org por un escáner y la separamos en sus **seis capas**. Cada una sale de un
renglón de CSS del código del sitio:

| # | Capa | El renglón que la crea | Archivo y línea en el código de ayemi.org | MDN |
|---|---|---|---|---|
| 1 | **Aurora** (fondo de la página) | `animation: luz-deriva 26s var(--ay-curva-corriente) infinite alternate;` | `src/styles/ayemi-luz.css:67` (y `@keyframes luz-deriva`, renglones 90 a 97) | [`@keyframes`](https://developer.mozilla.org/en-US/docs/Web/CSS/@keyframes) · [`radial-gradient()`](https://developer.mozilla.org/en-US/docs/Web/CSS/gradient/radial-gradient) |
| 2 | **Cristal** | `background: linear-gradient(180deg, var(--ay-cristal-fuerte), var(--ay-cristal));` | `src/styles/ayemi-luz.css:132` | [`linear-gradient()`](https://developer.mozilla.org/en-US/docs/Web/CSS/gradient/linear-gradient) |
| 3 | **Borde** | `border: 1px solid var(--ay-cristal-borde);` | `src/styles/ayemi-luz.css:133` | [`border`](https://developer.mozilla.org/en-US/docs/Web/CSS/border) |
| 4 | **Sombras** | `box-shadow: var(--ay-cristal-brillo), var(--ay-elevacion-1);` | `src/styles/ayemi-luz.css:134` | [`box-shadow`](https://developer.mozilla.org/en-US/docs/Web/CSS/box-shadow) |
| 5 | **Marco de navegador** | `background: color-mix(in oklab, var(--ay-materia) 70%, var(--ay-borde-fuerte));` | `src/styles/luz-portafolio.css:62` (el primer punto, de cobre) | [`color-mix()`](https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/color-mix) |
| 6 | **Barra de cristal** | `backdrop-filter: blur(var(--ay-desenfoque)) saturate(1.4);` | `src/styles/ayemi-luz.css:123` (la regla `.luz-cristal`) | [`backdrop-filter`](https://developer.mozilla.org/en-US/docs/Web/CSS/backdrop-filter) |

Y al final, **la luz que sigue al puntero**: `480px circle at var(--mx, 50%) var(--my, 0%),`
(`src/styles/ayemi-luz.css:154`), que se enciende con `:hover` (renglones 177 a 181).

**Los valores** (tema oscuro, `src/styles/ayemi-tokens.css`):

| Token | Valor | Renglón |
|---|---|---|
| `--ay-cristal` | `rgb(255 255 255 / 0.035)`: blanco al 3.5 % | 218 |
| `--ay-cristal-fuerte` | `rgb(255 255 255 / 0.06)`: blanco al 6 % | 219 |
| `--ay-cristal-borde` | `rgb(255 255 255 / 0.09)`: blanco al 9 % | 220 |
| `--ay-cristal-brillo` | `inset 0 1px 0 0 rgb(255 255 255 / 0.08)`: una línea de luz por dentro, arriba | 222 |
| `--ay-desenfoque` | `20px` | 223 |
| `--ay-elevacion-1` | `0 1px 2px rgb(0 0 0 / 0.5), 0 8px 24px -8px rgb(0 0 0 / 0.6)`: la sombra de abajo | 228 |
| `--ay-radio-2xl` | `24px`: las esquinas | 164 |

**La sorpresa:** el cristal de la tarjeta **no** usa `backdrop-filter`. Es un degradado de blanco casi transparente
(del 6 al 3.5 %), un borde de un píxel y dos sombras. El desenfoque lo lleva **la barra de arriba**, y se ve cuando la
tarjeta pasa por debajo al bajar la página.

| Archivo | Qué tiene |
|---|---|
| [`tarjeta.html`](tarjeta.html) | La tarjeta con el CSS real de ayemi.org (los tokens ya con su valor), la barra de cristal encima y **seis casillas para apagar cada capa** |
| [`comandos.md`](comandos.md) | Cómo abrirla, apagar capas y ver las mismas reglas en ayemi.org con las herramientas de desarrollo de Chrome |

## Córrelo

Abre `tarjeta.html` en tu navegador (doble clic). No necesita instalar nada. Pasa el puntero por la tarjeta, baja la
página y apaga las casillas una por una.

**Compatibilidad:** `backdrop-filter` funciona en los navegadores actuales desde septiembre de 2024 (MDN, Baseline
2024). En un navegador viejo la barra queda semitransparente y se sigue leyendo.

## Programas y sitios

| Recurso | Enlace |
|---|---|
| La tarjeta real | https://ayemi.org/proyectos |
| `backdrop-filter` (MDN) | https://developer.mozilla.org/en-US/docs/Web/CSS/backdrop-filter |
| `linear-gradient()` (MDN) | https://developer.mozilla.org/en-US/docs/Web/CSS/gradient/linear-gradient |
| `radial-gradient()` (MDN) | https://developer.mozilla.org/en-US/docs/Web/CSS/gradient/radial-gradient |
| `border` (MDN) | https://developer.mozilla.org/en-US/docs/Web/CSS/border |
| `box-shadow` (MDN) | https://developer.mozilla.org/en-US/docs/Web/CSS/box-shadow |
| `@keyframes` (MDN) | https://developer.mozilla.org/en-US/docs/Web/CSS/@keyframes |
| `mask-composite` (MDN, el filo que se enciende) | https://developer.mozilla.org/en-US/docs/Web/CSS/mask-composite |
| `color-mix()` (MDN) | https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/color-mix |
| Video anterior: la tarjeta de vidrio | [`../w6-efecto-vidrio/`](../w6-efecto-vidrio/) |

Código de ayemi.org revisado y propiedades verificadas en MDN el 24 de diciembre de 2026. Ayemi no tiene relación con
Mozilla.

---
Código: MIT · Guía: CC BY-SA 4.0 · ¿Quieres una página así para tu proyecto? La construimos: https://ayemi.org/enlaces
