# Cómo funciona `cadena.html`, renglón por renglón

Ábrelo con doble clic en tu navegador para probarlo, y con cualquier editor de texto para leerlo. Los números de
renglón son los del archivo.

## 1. Vaciar la lista en cada clic (renglones 26 a 29)

```js
window.addEventListener('click', () => {
  lista.replaceChildren();
  foco.classList.remove('encendido');
}, true);
```

Es una escucha **de captura** (`true`) en `window`, la primera pieza de la ruta: corre antes que todo lo demás, así
que cada clic empieza con la lista vacía y el foco apagado.

## 2. Anotar por dónde pasa (renglones 32 a 39)

```js
function anotar(nombre) {
  return (e) => {
    const li = document.createElement('li');
    li.textContent =
      fases[e.eventPhase] + ' · ' + nombre;
    lista.append(li);
  };
}
```

`anotar('body')` devuelve una función que, cuando el evento pasa, agrega un renglón con la fase y el nodo.
`e.eventPhase` vale 1 en la captura, 2 en el objetivo y 3 en el burbujeo; `fases` (renglones 22 y 23) lo traduce a
palabras.

## 3. Las piezas de la ruta (renglones 41 a 47)

```js
const piezas = [
  [window, 'window'],
  [document, 'document'],
  [document.documentElement, 'html'],
  [document.body, 'body'],
  [boton, 'button'],
];
```

El botón está directo dentro de `body`, así que la ruta es `window`, `document`, `html` (que es
`document.documentElement`), `body` y el `button`.

## 4. Dos escuchas por pieza (renglones 49 a 56)

```js
for (const [nodo, nombre] of piezas) {
  // true: escucha de bajada (captura)
  nodo.addEventListener('click',
    anotar(nombre), true);
  // sin true: escucha de subida (burbujeo)
  nodo.addEventListener('click',
    anotar(nombre));
}
```

Con `true`, la función se llama **de bajada**, antes de llegar a los nodos de abajo. Sin `true` (si no lo pones, vale
`false`), se llama **de subida**. En el botón, que es el objetivo, las dos se llaman en la fase de objetivo.

## 5. El último eslabón (renglones 58 a 61)

```js
window.addEventListener('click', () => {
  foco.classList.add('encendido');
});
```

Escucha de burbujeo en `window`, registrada al final: es lo último que corre. Enciende el foco (`#foco.encendido` en
el CSS lo pone opaco y ámbar).

## Retos de cinco minutos

Abre `cadena.html` en un editor de texto, haz el cambio, guarda y recarga la página. Probamos los tres en Chrome.

1. **Todo de subida.** En el renglón 52, quita el `, true`:

   ```js
       anotar(nombre));
   ```

   Ya no hay renglones de captura: la lista empieza en `objetivo · button` y cada nodo de arriba sale **dos veces**,
   ahora de subida.

2. **Corta la cadena.** En el renglón 34, antes de `const li`, agrega:

   ```js
       if (nombre === 'body') e.stopPropagation();
   ```

   La lista se detiene en `captura · body`: el evento ya no baja al botón ni sube, y **el foco no se enciende**.

3. **Agrega un piso.** En el renglón 15, mete el botón en un `main`:

   ```html
   <main><button id="boton">Clic</button></main>
   ```

   y en `piezas`, después de la línea de `body`, agrega:

   ```js
     [document.querySelector('main'), 'main'],
   ```

   Ahora son **12 renglones**: `main` aparece de bajada y de subida.

¿Ya entendiste el burbujeo? Cuéntanos en los comentarios del video.
