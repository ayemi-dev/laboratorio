# La misma tarjeta, ahora con Tailwind CSS · la guía

**¿Ya conocías Tailwind o eres de CSS a mano?** Esta guía tiene las dos versiones de la tarjeta, cada clase traducida a
su CSS y una práctica de cinco minutos.

## 1. Las dos carpetas

| Carpeta | Archivos | Qué hace |
|---|---|---|
| `a-mano/` | `index.html`, `estilos.css`, `contador.js` | La tarjeta del video anterior: el HTML, una hoja de estilos aparte y el contador |
| `tailwind/` | `index.html`, `entrada.css`, `contador.js`, `package.json` | La misma tarjeta: el diseño va en clases dentro de `index.html`; `entrada.css` importa Tailwind y declara los colores |

`contador.js` es igual en las dos: cada clic en «Me gusta» suma uno.

## 2. La versión a mano

No necesita instalar nada. Abre `a-mano/index.html` en tu navegador (doble clic en el archivo).

## 3. La versión con Tailwind CSS

Necesitas Node.js (incluye npm) y una terminal: en Windows, Git Bash. Entra a la carpeta `tailwind` e instala Tailwind
CSS y su línea de comandos (las versiones están fijas en `package.json`: 4.3.5):

```bash
npm install
```

Compila la hoja de estilos:

```bash
npm run css
```

Ese comando corre `npx @tailwindcss/cli -i ./entrada.css -o ./salida.css`: revisa tus archivos, encuentra las clases que
usas y escribe en `salida.css` solo el CSS de esas clases. `index.html` ya la enlaza con
`<link rel="stylesheet" href="salida.css">`. Abre `tailwind/index.html` en tu navegador.

Si vas a cambiar clases, deja este otro comando corriendo en su terminal: rehace `salida.css` cada vez que guardas
(lo detienes con `Ctrl+C`):

```bash
npm run vigilar
```

`salida.css` no viene en el repositorio: siempre se genera con `npm run css`.

## 4. Cada clase, traducida

Lo que escribe Tailwind 4.3.5 por cada clase de la tarjeta (de su documentación). `--spacing` vale `0.25rem`.

| Clase | CSS | Igual en `estilos.css` |
|---|---|---|
| `max-w-80` | `max-width: calc(var(--spacing) * 80);` | `max-width: 20rem;` |
| `p-4` | `padding: calc(var(--spacing) * 4);` | `padding: 1rem;` |
| `rounded-xl` | `border-radius: var(--radius-xl);` (`0.75rem`) | `border-radius: 0.75rem;` |
| `bg-white` | fondo blanco | `background: #ffffff;` |
| `text-grafito` | `color` con nuestro Grafito | `color: #0e1217;` |
| `text-xl` | `font-size: var(--text-xl);` (`1.25rem`) y `line-height` con `--text-xl--line-height` (`calc(1.75 / 1.25)`) | `font-size: 1.25rem;` y `line-height: 1.75rem;` |
| `font-bold` | `font-weight: var(--font-weight-bold);` (`700`) | `font-weight: 700;` |
| `mt-2` / `mt-4` | `margin-top: calc(var(--spacing) * 2);` / `* 4` | `margin: 0.5rem 0 0;` / `margin-top: 1rem;` |
| `px-4 py-2` | `padding-inline` de `1rem` y `padding-block` de `0.5rem` | `padding: 0.5rem 1rem;` |
| `bg-cian` | fondo con nuestro Cian | `background: #0bc5ea;` |
| `hover:bg-cian-claro` | `bg-cian-claro` solo al pasar el mouse | `.tarjeta button:hover { … }` |
| `cursor-pointer` | `cursor: pointer;` | `cursor: pointer;` |
| `bg-grafito p-8` (en `body`) | fondo Grafito y relleno de `2rem` | `background: #0e1217;` y `padding: 2rem;` |

**Tres cosas que la versión a mano tiene que escribir y Tailwind no:**

- **Márgenes en cero.** La base de Tailwind (*Preflight*) quita los márgenes de títulos y párrafos, y deja los títulos
  del mismo tamaño y peso que el texto normal. Por eso `estilos.css` declara `margin: 0` y el tamaño del `h2`.
- **El botón sin estilo del navegador.** Con Tailwind, el botón parte sin borde ni fondo y hereda la letra; a mano,
  `border: 0` y `font: inherit`.
- **Los colores.** `bg-cian` y `text-grafito` no vienen con Tailwind: salen de `entrada.css`, que los declara con
  `@theme` (`--color-cian`, `--color-grafito`, `--color-cian-claro`). Cada variable `--color-…` crea sus clases
  `bg-…`, `text-…` y las demás de color.

**Sobre `hover:`.** Es una variante: se antepone a cualquier clase y la clase solo aplica en esa condición. En la
versión 4, Tailwind la escribe dentro de `@media (hover: hover)`.

## 5. Cuándo conviene y cuándo no

- **Conviene** cuando no quieres inventar nombres de clases ni saltar entre el HTML y la hoja de estilos: cada cambio
  toca solo el elemento que cambias.
- **No tanto** si repites las mismas clases en muchos lugares: la documentación recomienda un componente (en React,
  Svelte o Vue), una plantilla parcial o un poco de CSS propio.
- **Sugerencia:** para una página pequeña, como esta tarjeta sola, una hoja de CSS a mano alcanza.

Tailwind CSS 4 necesita un navegador reciente: Chrome 111, Safari 16.4 o Firefox 128 en adelante.

## 6. Practica en cinco minutos

Con `npm run vigilar` corriendo en la carpeta `tailwind`:

1. Abre las dos `index.html` con una ventana de 384 × 320 px en cada una. Compara las tarjetas y pulsa «Me gusta» en las dos.
2. En `tailwind/index.html`, cambia `p-4` por `p-8` y guarda. Recarga: la tarjeta tiene el doble de relleno (`2rem`).
3. Haz lo mismo a mano: en `a-mano/estilos.css`, dentro de `.tarjeta`, cambia `padding: 1rem;` por `padding: 2rem;`.
   Recarga y compara el relleno en la misma ventana de 384 × 320 px.
4. Quita `hover:bg-cian-claro` del botón en `tailwind/index.html` y guarda: al pasar el mouse, el botón ya no cambia
   de color. En la versión a mano, eso es borrar la regla `.tarjeta button:hover`.
5. Regresa todo como estaba (o vuelve a descargar los archivos).

## Fuentes

Documentación oficial de Tailwind CSS: clases de utilidad (`styling-with-utility-classes`), cómo detecta las clases
(`detecting-classes-in-source-files`), `padding`, `border-radius`, `max-width`, `margin`, `font-size`, `font-weight`,
variantes (`hover-focus-and-other-states`), `theme`, `preflight`, `compatibility` e instalación con su línea de
comandos (`installation/tailwind-cli`), todas en `https://tailwindcss.com/docs/`; versión en
`https://registry.npmjs.org/tailwindcss/latest`. Consultadas el 2 de diciembre de 2026. Ayemi no tiene relación con
Tailwind Labs.
