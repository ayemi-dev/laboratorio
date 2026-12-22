# Dibujo esto solo con código: un robot en SVG y CSS

Video del Laboratorio Ayemi: un robot que **se dibuja solo**, trazo por trazo, y al final **cobra vida** (salta,
saluda y parpadea). Todo es **un solo archivo**, [`robot.html`](robot.html), de 59 renglones, sin librerías y sin
instalar nada: solo necesitas un navegador.

## Cómo está hecho

El archivo tiene cinco partes, numeradas en sus comentarios.

| Parte | Renglones | Qué hace |
|---|---|---|
| Página y lienzo | 1–7 y 22 | Fondo oscuro; el `<svg>` ocupa el alto de la ventana; los trazos no tienen relleno, miden 6 de grueso y tienen puntas redondas |
| 1. Cada trazo se dibuja solo | 8–11 | El truco de raya y hueco (abajo) |
| 2. Al final, el robot cobra vida | 12–20 | Tres animaciones que se repiten cada segundo desde los 4.4 s |
| 3 y 4. El robot | 23–51 | Once figuras de SVG con la clase `t` |
| 5. Un trazo tras otro | 52–59 | Cinco renglones de JavaScript que ponen el orden |

### Las figuras

El robot son once figuras de SVG:

- `<path>` para la antena, la sonrisa, el corazón, los brazos y las piernas. MDN: `<path>` «is the generic element to
  define a shape. All the basic shapes can be created with a path element.»
- `<circle>` para la bola de la antena y los ojos: «an SVG basic shape, used to draw circles based on a center point
  and a radius.»
- `<rect>` para la cabeza y el cuerpo (con `rx`, las esquinas redondas).

Los colores van en el atributo `stroke` de cada figura o de su grupo `<g>`: ámbar `#F5A524`, cian `#0BC5EA`, blanco
`#E2E8F0`, rojo `#F0475E` y verde `#22C79B`.

### El truco: raya y hueco

```css
.t { stroke-dasharray: 1 2; stroke-dashoffset: 1;
  animation: trazo .6s ease-out forwards; }
@keyframes trazo { to { stroke-dashoffset: 0; } }
```

- `stroke-dasharray` dice cómo se reparte el contorno en rayas y huecos. MDN: «defining the pattern of dashes and gaps
  used to paint the outline of the shape.» Aquí: **una raya de 1 y un hueco de 2**.
- ¿1 qué? El guion de JavaScript le pone a cada figura `pathLength="1"`: le dice que **mide 1**, mida lo que mida de
  verdad. MDN: `pathLength` «lets authors specify a total length for the path, in user units», y el navegador ajusta
  las distancias «by scaling all distance computations using the ratio». Así, una raya de 1 cubre **la figura entera**,
  sea un ojo o una pierna.
- `stroke-dashoffset` corre esa raya. MDN: «defining an offset on the rendering of the associated dash array.»
  Empieza en **1**: la raya queda fuera de la figura y solo se ve el hueco (no se ve nada).
- La animación `trazo` lleva el corrimiento **de 1 a 0** en 0.6 s: la raya entra y **la figura se dibuja**.
  `@keyframes` «controls the intermediate steps in a CSS animation sequence by defining styles for keyframes» y
  `animation` «applies an animation between styles». `forwards` hace que, al terminar, se quede dibujada.

¿Por qué un hueco de 2 y no de 1? Con `1 1`, el patrón vuelve a empezar justo al final de la figura y la punta redonda
deja **un puntito** visible antes de dibujar. Con un hueco más largo, no.

### La vida

```css
.vivo { transform-box: fill-box;
  transform-origin: center; animation:
  var(--a) 1s 4.4s ease-in-out infinite; }
```

Cada grupo con la clase `vivo` dice en su variable `--a` qué animación usa: el robot entero `salto` (sube 14), el
brazo derecho `saludo` (gira −25°) y los ojos `parpadeo` (se aplastan a 0.1 un instante). Empiezan a los **4.4 s**,
cuando ya terminó el dibujo, y se repiten cada segundo.

`transform-box: fill-box` hace que el giro y el aplastado se midan con la caja de la propia figura. MDN: «The object
bounding box is used as the reference box.» Por eso los ojos parpadean en su lugar y, con `.brazo { transform-origin:
0 100%; }` (la esquina de abajo a la izquierda de su caja, que es el hombro), el brazo gira desde el hombro.
`translate`, `rotate` y `scale` son propiedades sueltas que se aplican igual que `transform` (la misma página de MDN las
nombra: «individual transform properties translate, scale, and rotate»).

### Un trazo tras otro

```js
const trazos = document.querySelectorAll('.t');
trazos.forEach((e, i) => {
  e.setAttribute('pathLength', 1);
  e.style.animationDelay = i * .35 + 's';
});
```

Toma las once figuras con la clase `t` en el orden en que están escritas, les pone `pathLength="1"` y a la figura
número `i` le da un retraso de `i × 0.35` s. `animation-delay` «specifies the amount of time to wait from applying the
animation to an element before beginning to perform the animation». La antena sale a los 0 s, la bola a los 0.35 s,
la cabeza a los 0.70 s… y las piernas a los 3.50 s.

## Pruébalo

En [`comandos.md`](comandos.md) están los pasos: crear el archivo, abrirlo en tu navegador y tres cambios para dibujar
el tuyo.

## Archivos

| Archivo | Para qué |
|---|---|
| [`robot.html`](robot.html) | El robot completo: 59 renglones de HTML, SVG, CSS y JavaScript |
| [`comandos.md`](comandos.md) | Cómo abrirlo y tres cambios para practicar |

## Fuentes

| Recurso | Enlace |
|---|---|
| MDN · `stroke-dasharray` | https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/stroke-dasharray |
| MDN · `stroke-dashoffset` | https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/stroke-dashoffset |
| MDN · `pathLength` | https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/pathLength |
| MDN · `animation` | https://developer.mozilla.org/es/docs/Web/CSS/Reference/Properties/animation |
| MDN · `@keyframes` | https://developer.mozilla.org/es/docs/Web/CSS/Reference/At-rules/@keyframes |
| MDN · `animation-delay` | https://developer.mozilla.org/es/docs/Web/CSS/Reference/Properties/animation-delay |
| MDN · `transform-box` | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transform-box |
| MDN · `<path>` | https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path |
| MDN · `<circle>` | https://developer.mozilla.org/es/docs/Web/SVG/Reference/Element/circle |

Datos verificados el 22 de diciembre de 2026 en MDN Web Docs; el archivo se probó en Chrome 159. Ayemi no tiene
relación con Mozilla ni con Google.

---
Guía: CC BY-SA 4.0 · ¿Quieres tu página web a la medida? La construimos: https://ayemi.org/enlaces
