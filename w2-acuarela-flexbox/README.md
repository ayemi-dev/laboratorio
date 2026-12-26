# Flexbox en acuarela: justify-content y align-items

Video de la serie **Web desde cero** del Laboratorio Ayemi. Tres cajas de colores, pintadas en acuarela, se acomodan
solas con dos propiedades de CSS. Esta guía tiene el archivo que usamos para medir cada acomodo del video: ábrelo y
cambia los valores tú.

**¿Qué propiedad de CSS te cuesta más?**

## El caso

Un contenedor con `display: flex` pone a sus hijos en fila. Desde ahí, dos propiedades los mueven:

- **`justify-content`** los reparte **a lo largo** de la fila (el eje principal).
- **`align-items`** los acomoda **a lo alto** (el eje cruzado).

La regla del video es esta, tal cual está en [`acuarela.html`](acuarela.html), renglones 9 a 13:

```css
.contenedor {
  display: flex;
  justify-content: flex-start;
  align-items: flex-start;
}
```

En el video cambian los valores de los dos renglones del medio. Cada acomodo que se ve es el que da Chrome con esta
misma página: se midió la posición de cada caja con el navegador, no se dibujó a ojo.

## Lo que hace cada valor

Con la fila de izquierda a derecha (el valor de partida de `flex-direction` es `row`):

| Propiedad | Valor | Qué pasa con las tres cajas |
|---|---|---|
| `justify-content` | `flex-start` | Juntas, al principio de la fila (a la izquierda) |
| `justify-content` | `center` | Juntas, al centro de la fila |
| `justify-content` | `space-between` | La primera al principio, la última al final y el espacio libre repartido entre ellas |
| `justify-content` | `flex-end` | Juntas, al final de la fila (a la derecha) |
| `align-items` | `flex-start` | Arriba |
| `align-items` | `center` | Al centro, a lo alto |
| `align-items` | `flex-end` | Abajo |

Con `justify-content: center` y `align-items: center` a la vez, las cajas quedan **centradas en las dos
direcciones**: el centrado del final del video.

`gap: 16px` (en la regla `.papel`) deja 16 píxeles entre caja y caja cuando están juntas.

## Por qué las cajas no se estiran

`align-items` también acepta `stretch`, que estira a los hijos a lo alto del contenedor. Aquí las cajas tienen
`height: 140px`, así que no se estiran: por eso se ve claro cómo suben y bajan.

## Pruébalo

Los pasos están en [`comandos.md`](comandos.md). No hace falta instalar nada: solo un navegador.

## Fuentes oficiales

Revisadas el 26 de diciembre de 2026 en MDN Web Docs (Ayemi no tiene relación con Mozilla):

- [`justify-content`](https://developer.mozilla.org/en-US/docs/Web/CSS/justify-content): «defines how the browser
  distributes space between and around content items along the main axis of a flex container». Disponible en los
  navegadores desde septiembre de 2015.
- [`align-items`](https://developer.mozilla.org/en-US/docs/Web/CSS/align-items): «sets the align-self value on all
  direct children as a group». Disponible en los navegadores desde septiembre de 2015.
- [`display`](https://developer.mozilla.org/en-US/docs/Web/CSS/display) (valor `flex`): «The element behaves like a
  block-level element and lays out its content according to the flexbox model.»
- [`flex-direction`](https://developer.mozilla.org/en-US/docs/Web/CSS/flex-direction): su valor de partida es `row`.
- [`gap`](https://developer.mozilla.org/en-US/docs/Web/CSS/gap)
- [Conceptos básicos de flexbox](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_flexible_box_layout/Basic_concepts_of_flexbox):
  «a one-dimensional layout model for distributing space between items».
- La especificación: [CSS Flexible Box Layout Module Level 1](https://www.w3.org/TR/css-flexbox-1/) (W3C).

## Archivos

| Archivo | Qué es |
|---|---|
| [`acuarela.html`](acuarela.html) | Las tres cajas, dos menús para cambiar `justify-content` y `align-items`, una casilla para hacer alto el contenedor y la regla que resulta, escrita debajo |
| [`comandos.md`](comandos.md) | Cómo abrirlo y probar cada valor, también desde las herramientas de desarrollo |
