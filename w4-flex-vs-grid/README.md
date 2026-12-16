# Flexbox o Grid: ¿cuál se rompe?

Video de la serie **Web desde cero** del Laboratorio Ayemi y continuación de
[los tres pilares de la web](../w1-tres-pilares-web/),
[la misma tarjeta con Tailwind CSS](../w2-tailwind-css/) y
[la misma tarjeta con modo oscuro](../w3-modo-oscuro/).

**¿Tú usas más Flexbox o Grid?**

## El caso

La misma galería de seis tarjetas, hecha dos veces: una con **Flexbox** y otra con **Grid**. En una ventana ancha se
ven iguales. Al angostar la ventana, la de Flexbox se descuadra: cuando caben cinco por fila, la sexta tarjeta se
estira y ocupa toda la fila de abajo. La de Grid conserva sus columnas.

| Galería | Cómo se reparte | Lo que pasa en la última fila |
|---|---|---|
| Flexbox (`.galeria-flex`) | `flex-wrap: wrap` y `flex: 1 1 112px` en cada tarjeta | Cada fila reparte su espacio por separado: las tarjetas que sobran se estiran |
| Grid (`.galeria-grid`) | `repeat(auto-fill, minmax(112px, 1fr))` | Las tarjetas que sobran se quedan en las mismas columnas de arriba |

Los tamaños de letra son grandes a propósito: así se leen en el video.

## Córrelo

No necesita instalar nada. Descarga [`index.html`](index.html) y [`estilos.css`](estilos.css) en la misma carpeta,
abre `index.html` en tu navegador (doble clic) y haz la ventana más angosta arrastrando su borde. La explicación y la
práctica de cinco minutos están en [`comandos.md`](comandos.md).

## Programas y sitios

| Recurso | Enlace |
|---|---|
| Grid y Flexbox: una o dos dimensiones (MDN) | https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_grid_layout/Relationship_of_grid_layout_with_other_layout_methods |
| Flexbox en varias líneas (MDN) | https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_flexible_box_layout/Basic_concepts_of_flexbox |
| `flex` (MDN) | https://developer.mozilla.org/en-US/docs/Web/CSS/flex |
| `flex-wrap` (MDN) | https://developer.mozilla.org/en-US/docs/Web/CSS/flex-wrap |
| `repeat()` (MDN) | https://developer.mozilla.org/en-US/docs/Web/CSS/repeat |
| `minmax()` (MDN) | https://developer.mozilla.org/en-US/docs/Web/CSS/minmax |
| Video anterior: la misma tarjeta con modo oscuro | [`../w3-modo-oscuro/`](../w3-modo-oscuro/) |

Datos verificados el 9 de diciembre de 2026 en MDN. Ayemi no tiene relación con Mozilla.

---
Código: MIT · Guía: CC BY-SA 4.0 · ¿Necesitas tu página o tu sistema a la medida? Lo construimos: https://ayemi.org/enlaces
