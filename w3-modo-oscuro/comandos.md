# La misma tarjeta, ahora con modo oscuro · la guía

**¿Tú usas el modo oscuro o el claro? ¿Por qué?** Esta guía tiene las dos versiones de la tarjeta con modo oscuro
automático, cómo probarlo sin cambiar tu teléfono y una práctica de cinco minutos.

## 1. Cómo sabe la página qué tema quieres

`prefers-color-scheme` es una característica de medios de CSS: detecta si pediste un tema claro u oscuro, y esa
preferencia viene de tu sistema operativo (el modo claro u oscuro del teléfono o la computadora) o de tu navegador.
Tiene dos valores:

- `light`: prefieres un tema claro, **o no elegiste nada**.
- `dark`: prefieres un tema oscuro.

Funciona en los navegadores actuales desde enero de 2020 (MDN la marca como «Widely available»).

## 2. Las dos versiones

### A mano (`a-mano/`)

Los colores claros van en las reglas de siempre. Al final de `estilos.css`, una consulta de medios (`@media`) aplica
otros colores **solo** si el sistema pide tema oscuro:

```css
@media (prefers-color-scheme: dark) {
  body {
    background: #0e1217;
  }

  .tarjeta {
    background: #1a1d21;
    color: #e2e8f0;
  }
}
```

Lo que no está dentro del bloque (el relleno, las esquinas, el botón) no cambia.

`.tarjeta` lleva `box-sizing: border-box`: así su ancho máximo de `20rem` incluye el relleno, igual que en Tailwind.

### Con Tailwind CSS (`tailwind/`)

Cada color oscuro es una clase con el prefijo `dark:`. Sin prefijo, la clase aplica siempre; con `dark:`, solo en
modo oscuro:

| Elemento | Tema claro | Tema oscuro |
|---|---|---|
| `body` | `bg-grafito-claro` | `dark:bg-grafito` |
| `article` (fondo) | `bg-white` | `dark:bg-grafito-medio` |
| `article` (texto) | `text-grafito` | `dark:text-grafito-claro` |

Por defecto, `dark:` usa la misma preferencia del sistema: Tailwind lo escribe dentro de
`@media (prefers-color-scheme: dark)`. (También se puede cambiar para usar un botón propio, pero eso es otro video.)

El botón lleva `text-grafito`: si no, heredaría el texto claro de la tarjeta en modo oscuro y perdería contraste sobre
el cian.

Los colores salen de `entrada.css`, que los declara con `@theme` (`--color-grafito`, `--color-grafito-medio`,
`--color-grafito-claro`, `--color-cian` y `--color-cian-claro`): cada variable `--color-…` crea sus clases `bg-…`,
`text-…` y las demás de color.

Para compilar, desde la carpeta `tailwind`:

```bash
npm install
```

```bash
npm run css
```

`npm run css` escribe `salida.css`. Abre `tailwind/index.html` en tu navegador.

## 3. Pruébalo sin cambiar tu teléfono

En Google Chrome, con la página abierta:

1. Abre las herramientas para desarrolladores (`F12`) y, en el menú de tres puntos, **More tools → Rendering**.
2. Busca **Emulate CSS media feature prefers-color-scheme** y elige `prefers-color-scheme:dark`.
3. Recarga la página: la tarjeta se pone oscura. Con `prefers-color-scheme:light` vuelve a clara; con
   **No emulation**, sigue a tu sistema.

## 4. Practica en cinco minutos

Con `npm run vigilar` corriendo en la carpeta `tailwind` (rehace `salida.css` cada vez que guardas; lo detienes con
`Ctrl+C`):

```bash
npm run vigilar
```

1. Abre las dos `index.html` y ponlas en modo oscuro (sección 3). Las dos tarjetas se oscurecen.
2. En `tailwind/index.html`, borra `dark:bg-grafito-medio` y guarda. Si el fondo sigue oscuro, detén el observador
   con `Ctrl+C`, vuelve a compilar con el comando de abajo y recarga. La tarjeta queda blanca y el texto claro
   casi no se lee. Por eso cada color de fondo oscuro va con su color de texto.

   ```bash
   npm run css
   ```
3. Haz lo mismo a mano: en `a-mano/estilos.css`, dentro del bloque `@media`, borra `background: #1a1d21;`. Recarga y
   compara.
4. Regresa todo como estaba (o vuelve a descargar los archivos). Si detuviste el observador, vuelve a compilar con
   `npm run css` y recarga para recuperar el fondo oscuro.

## Fuentes

MDN: `prefers-color-scheme` (modificada el 10 de noviembre de 2026) y `@media` (7 de octubre de 2026). Tailwind CSS:
`dark-mode`, `hover-focus-and-other-states` y `theme`, en `https://tailwindcss.com/docs/`; versión en
`https://registry.npmjs.org/tailwindcss/latest`. Chrome DevTools: `emulate-css`, en
`https://developer.chrome.com/docs/devtools/rendering/`. Consultadas el 3 de diciembre de 2026. Ayemi no tiene relación
con Mozilla, Tailwind Labs ni Google.
