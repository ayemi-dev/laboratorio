# La tarjeta de vidrio, solo con CSS · la guía

**¿Qué le pondrías de vidrio a tu página?** Esta guía explica las 4 líneas de CSS que convierten la tarjeta en vidrio
esmerilado, el fondo que se mueve detrás, el vidrio en modo oscuro, cómo cuidar el contraste del texto y una práctica de
cinco minutos.

No hace falta instalar nada: abre `index.html` en tu navegador con doble clic. Cada vez que guardes `estilos.css`,
recarga la página.

## 1. El vidrio (renglones 89 a 95, 4 líneas)

```css
.tarjeta {
  background: rgb(255 255 255 / 0.4);
  backdrop-filter: blur(12px);
  border: 1px solid rgb(255 255 255 / 0.6);
  box-shadow: 0 8px 24px rgb(14 18 23 / 0.2);
}
```

1. **`background: rgb(255 255 255 / 0.4);`** cambia el blanco sólido de antes por blanco al 40 %. El número después de
   la barra es la transparencia: `0` es invisible y `1` es sólido. Sin esta línea no habría vidrio: `backdrop-filter`
   solo se ve si la tarjeta deja ver lo de atrás.
2. **`backdrop-filter: blur(12px);`** desenfoca todo lo que queda **detrás** de la tarjeta (no la tarjeta ni su
   texto). `12px` dice cuánto: más píxeles, más esmerilado.
3. **`border: 1px solid rgb(255 255 255 / 0.6);`** es el «borde de luz»: una línea blanca al 60 % que marca el canto
   del vidrio.
4. **`box-shadow: 0 8px 24px rgb(14 18 23 / 0.2);`** es la sombra suave: 8 px hacia abajo, difuminada 24 px, en
   Grafito 900 al 20 %. Despega la tarjeta del fondo.

La regla va **después** de la `.tarjeta` del principio: las dos tienen el mismo selector, así que gana la última en los
valores que repite (`background`) y suma los que no estaban (`backdrop-filter`, `border`, `box-shadow`).

## 2. El escenario: el fondo que se mueve (renglones 56 a 87)

Un vidrio sobre un fondo liso no se nota: hace falta algo detrás. Son dos manchas redondas que van y vuelven, con lo
mismo que viste en [el botón que late](../w5-animacion-css/):

- `body::before` y `body::after` crean dos elementos sin tocar el HTML. Con `content: "";` existen aunque no tengan
  texto, y `width`, `height` y `border-radius: 50%` los hacen círculos.
- `position: absolute;` los coloca con `top` y `left`, y `z-index: -1;` los manda **detrás** de la tarjeta.
- La azul (`#3b4fe3`) y la verde (`#22c79b`) son colores de la marca.
- `@keyframes flotar` solo dice el final: 8rem a la derecha. `alternate` hace que vaya y vuelva; la verde usa
  `alternate-reverse`, así que se mueve al revés que la azul.
- `body { overflow-x: hidden; }` evita que la verde, cuando sale por la derecha, abra una barra de desplazamiento.

No es parte de las 4 líneas: es lo que hay detrás del vidrio. En tu página, el fondo puede ser una foto, un degradado o
cualquier contenido.

## 3. El vidrio en modo oscuro (renglones 97 a 103)

La tarjeta de W3 tiene modo oscuro: texto claro sobre fondo oscuro. Si el vidrio fuera blanco también en modo oscuro,
el texto claro no se leería. Por eso, con `prefers-color-scheme: dark`, el vidrio pasa a Grafito 800 al 60 % y el borde
de luz baja al 15 %:

```css
@media (prefers-color-scheme: dark) {
  .tarjeta {
    background: rgb(26 29 33 / 0.6);
    border-color: rgb(255 255 255 / 0.15);
  }
}
```

**Para probarlo sin cambiar tu sistema**, en Google Chrome: herramientas para desarrolladores (`F12`), menú de tres
puntos, **More tools → Rendering**, y en **Emulate CSS media feature prefers-color-scheme** elige
`prefers-color-scheme:dark`. Recarga la página.

## 4. ¿Se lee el texto? El contraste

El vidrio es bonito, pero el texto tiene que leerse. Las pautas de accesibilidad WCAG 2.2 piden un contraste de
**4.5:1 o más** para el texto normal (3:1 para el texto grande), sin redondear.

En el video medimos el texto de la tarjeta contra lo que tiene detrás, píxel por píxel, en los 240 cuadros de la
captura: el mínimo fue **8.0:1** en tema claro y **5.9:1** en tema oscuro.

Lo que lo asegura es el **40 % de blanco** de la línea 1: aunque una mancha oscura pase detrás, el vidrio la aclara lo
suficiente. Si bajas ese número, el vidrio se ve más transparente, pero el texto pierde contraste (lo pruebas en la
sección 6).

Hay una preferencia del sistema para quien pide **menos transparencias**, `prefers-reduced-transparency`, pero todavía
no funciona en varios de los navegadores más usados (MDN la marca como experimental y no Baseline). Por eso esta guía
no depende de ella: el vidrio ya se lee sin eso.

## 5. Quien pide menos movimiento (renglones 105 a 111)

```css
@media (prefers-reduced-motion: reduce) {
  body::before,
  body::after {
    animation: none;
  }
}
```

Con esa preferencia, las manchas se quedan quietas y el vidrio sigue igual. En Chrome se prueba en el mismo panel
**Rendering**, con **Emulate CSS media feature prefers-reduced-motion** en `prefers-reduced-motion:reduce`.

## 6. Practica en cinco minutos

Cambia un valor a la vez en `estilos.css`, guarda y recarga:

1. Cambia `blur(12px)` por `blur(2px)`: casi no se esmerila. Luego por `blur(30px)`: las manchas se vuelven una nube.
2. Borra la línea de `backdrop-filter`: el vidrio queda transparente y las manchas se ven nítidas detrás del texto.
3. Cambia el `0.4` de la línea 1 por `0.1`: el contraste baja a 4.8:1, todavía por encima del mínimo; con colores más oscuros detrás bajaría más. Luego por `0.8`: casi blanco, el vidrio apenas se nota.
4. Cambia el `#22c79b` de `body::after` por `#f5a524`: la mancha verde pasa a ámbar.
5. Cambia `4s` por `1s` en `animation: flotar 4s ease-in-out infinite alternate;`: las manchas corren.
6. Regresa todo como estaba (o vuelve a descargar los archivos).

## Fuentes

MDN: `backdrop-filter` (modificada el 10 de noviembre de 2026; Baseline 2024, «Newly available» desde septiembre de
2024), `blur()` (25 de noviembre de 2026), `rgb()` (18 de abril de 2026), `border` (17 de septiembre de 2026),
`box-shadow` (16 de septiembre de 2026), `prefers-reduced-transparency` (20 de abril de 2026), `@keyframes`,
`animation` y `prefers-reduced-motion`, en `https://developer.mozilla.org/en-US/docs/Web/CSS/`. W3C: «Understanding
SC 1.4.3: Contrast (Minimum)», WCAG 2.2 (actualizada el 16 de noviembre de 2026). Consultadas el 19 de diciembre de
2026. Ayemi no tiene relación con Mozilla, el W3C ni Google.
