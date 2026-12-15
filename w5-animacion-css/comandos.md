# El botón que late, solo con CSS · la guía

**¿Qué animarías tú en tu página?** Esta guía explica las 23 líneas de CSS que hacen latir el botón y soltar
corazones, cómo respetar a quien pide menos movimiento y una práctica de cinco minutos.

No hace falta instalar nada: abre `index.html` en tu navegador con doble clic. Cada vez que guardes `estilos.css`,
recarga la página.

## 1. Cómo se arma una animación de CSS

Son dos partes:

- **`@keyframes nombre { … }`** dice cómo se ve el elemento en ciertos momentos de la animación (los «fotogramas
  clave»): `from` o `0%` es el inicio, `to` o `100%` el final, y puedes poner cualquier porcentaje en medio.
- **`animation: nombre duración infinite;`** se la aplica a un elemento: qué animación, cuánto dura cada vuelta y,
  con `infinite`, que se repita sin fin.

**El truco que ahorra líneas:** si no escribes el inicio o el final, el navegador usa los estilos que el elemento ya
tiene. Por eso `latido` solo trae `50%` y `subir` solo trae `to`.

## 2. El latido (renglones 57 a 65, 8 líneas)

```css
.tarjeta button {
  position: relative;
  margin-top: 3rem;
  animation: latido 1s infinite;
}

@keyframes latido {
  50% { transform: scale(1.15); }
}
```

- `animation: latido 1s infinite;`: cada vuelta dura un segundo y se repite sin fin.
- A la mitad (`50%`), el botón mide 1.15 veces su tamaño (`scale(1.15)`). Al inicio y al final no dice nada, así que
  vuelve a su tamaño normal: crece y se encoge, como un latido.
- `position: relative;` prepara el botón para que el corazón se coloque respecto a él (sección 3).
- `margin-top: 3rem;` reemplaza el `1rem` de antes: deja espacio para que el corazón suba sin pisar el texto de arriba.

## 3. Los corazones (renglones 67 a 82, 15 líneas)

```css
.tarjeta button::after {
  content: "\2665";
  position: absolute;
  bottom: 100%;
  left: 0;
  width: 100%;
  color: #0bc5ea;
  animation: subir 1s infinite;
}

@keyframes subir {
  to {
    transform: translateY(-24px);
    opacity: 0;
  }
}
```

- `::after` crea un elemento extra, el último hijo del botón, sin tocar el HTML. Su contenido es el corazón:
  `"\2665"` es el carácter ♥ escrito como código, para que el archivo no dependa de cómo se guarde.
- `position: absolute;` con `bottom: 100%;` lo pone justo encima del botón; `left: 0;` y `width: 100%;` le dan el
  ancho del botón, y como el texto del botón va centrado, el corazón también.
- `subir` solo dice cómo termina: 24 px más arriba (`translateY(-24px)`) y transparente (`opacity: 0`). Empieza donde
  está, se mueve y se desvanece; al repetirse, sale otro corazón.
- Las dos animaciones duran `1s`: el corazón sale al ritmo del latido.

## 4. Quien pide menos movimiento (renglones 84 a 90)

Hay personas a las que el movimiento en pantalla les marea o les distrae, y lo apagan en su sistema («reducir
movimiento»). `prefers-reduced-motion` lo detecta:

```css
@media (prefers-reduced-motion: reduce) {
  .tarjeta button,
  .tarjeta button::after {
    animation: none;
  }
}
```

Con esa preferencia, la tarjeta se queda quieta y el corazón queda fijo encima del botón. No es parte de las 23 líneas
de la animación, pero conviene ponerlo siempre.

**Para probarlo sin cambiar tu sistema**, en Google Chrome: herramientas para desarrolladores (`F12`), menú de tres
puntos, **More tools → Rendering**, y en **Emulate CSS media feature prefers-reduced-motion** elige
`prefers-reduced-motion:reduce`.

## 5. Practica en cinco minutos

Cambia un valor a la vez en `estilos.css`, guarda y recarga:

1. En `animation: latido 1s infinite;` pon `0.5s`: late el doble de rápido (y el corazón sigue con `1s`, ya no van
   juntos; ponle `0.5s` también a `subir`).
2. Cambia `scale(1.15)` por `scale(1.4)`: el latido se nota más.
3. Cambia `"\2665"` por `"\2605"`: ahora suelta estrellas.
4. Cambia `-24px` por `-64px`: el corazón sube más alto y pasa encima del texto de arriba. Por eso el margen es de
   `3rem`.
5. Borra `infinite` en las dos animaciones: late una sola vez al abrir la página.
6. Regresa todo como estaba (o vuelve a descargar los archivos).

## Fuentes

MDN: «Using CSS animations» (modificada el 10 de noviembre de 2026), `@keyframes` (23 de abril de 2026), `animation`,
`transform-function/scale` (18 de abril de 2026), `::after` (17 de abril de 2026), `content` y
`@media/prefers-reduced-motion` (10 de junio de 2026), en `https://developer.mozilla.org/en-US/docs/Web/CSS/`.
Consultadas el 9 de diciembre de 2026. Ayemi no tiene relación con Mozilla ni con Google.
