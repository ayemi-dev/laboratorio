# El «Me gusta» que no vuelve a 0 · la guía

**¿Qué te gustaría que tu página recordara?** Esta guía explica las tres líneas de `localStorage` que hacen que el
contador «Me gusta» no vuelva a 0 al recargar, cómo ver y borrar lo guardado, y una práctica de cinco minutos.

## 1. Córrelo con un servidor local

MDN avisa que, en las páginas abiertas directo desde un archivo (las que empiezan con `file:`), cómo se comporta
`localStorage` no está definido y puede variar entre navegadores. Por eso la probamos servida en local.

Dentro de la carpeta descargada (necesitas Python 3):

```bash
python -m http.server 8000
```

En Windows, si `python` no responde, usa:

```bash
py -m http.server 8000
```

Abre `http://localhost:8000` en tu navegador. Para apagar el servidor, vuelve a la terminal y pulsa `Ctrl+C`.

## 2. Por qué volvía a 0

En W1, `me-gusta.js` empezaba así:

```js
let total = 0;
```

Cada vez que recargas, el navegador vuelve a correr el archivo desde arriba: `total` nace otra vez en `0`. El número
solo vivía en la memoria de esa visita.

## 3. Las tres líneas

```js
const boton =
  document.querySelector("#boton");
const cuenta =
  document.querySelector("#cuenta");
let total = Number(localStorage.getItem("total"));
cuenta.textContent = total;

boton.addEventListener("click", () => {
  total = total + 1;
  cuenta.textContent = total;
  localStorage.setItem("total", total);
});
```

- **Renglón 5, lee:** `localStorage.getItem("total")` devuelve lo guardado con la llave `"total"`. Si la llave no
  existe (la primera visita), devuelve `null`. `Number(null)` da `0`, así que la primera vez empieza en 0 sin un `if`.
- **Renglón 6, muestra:** pone en el botón el número leído. Sin esta línea, el botón diría «0» hasta el primer clic,
  aunque lo guardado fuera 3.
- **Renglón 11, guarda:** `localStorage.setItem("total", total)` crea la llave o, si ya existe, cambia su valor.
- **¿Por qué `Number`?** `localStorage` solo guarda texto: el 3 se guarda como `"3"`. Sin `Number`, `"3" + 1` daría
  `"31"` (une textos en vez de sumar). `Number("3")` da `3`.

Lo guardado en `localStorage` no caduca: sigue ahí aunque cierres el navegador y lo vuelvas a abrir. Es de cada sitio
(cada origen: `http://localhost:8000` tiene el suyo) y de cada navegador: no viaja a otro equipo ni a otra persona.

## 4. Ver y borrar lo guardado

**En la consola** (herramientas para desarrolladores, `F12`, pestaña **Console**), escribe una línea a la vez:

```js
localStorage.getItem("total")
```

Responde `'3'`, entre comillas: es texto. Para borrar solo esa llave:

```js
localStorage.removeItem("total")
```

Recarga y el botón vuelve a 0.

**En Google Chrome, sin escribir código:** en las herramientas para desarrolladores ve a **Application** >
**Storage**, despliega **Local Storage** y haz clic en `http://localhost:8000`. Verás la llave `total` y su valor.
Selecciónala y pulsa **Delete** para borrarla, o **Clear all** para borrar todas.

## 5. Practica en cinco minutos

Cambia una cosa a la vez en `me-gusta.js`, guarda y recarga:

1. Toca el botón tres veces y recarga: sigue en 3. Cierra la pestaña, vuelve a abrir `http://localhost:8000`: sigue
   en 3.
2. Borra el renglón 11 (`localStorage.setItem…`), guarda y recarga: muestra lo último que se guardó, pero los clics
   nuevos se pierden al recargar.
3. Vuelve a ponerlo y quita `Number(` y su `)` del renglón 5: tras recargar con algo guardado, un clic muestra `31`
   en vez de 4. Es el texto `"3"` unido con `1`.
4. Regresa el renglón 5 como estaba y borra la llave (sección 4): vuelve a 0.
5. Abre `http://localhost:8000` en una ventana de incógnito: empieza en 0, porque tiene su propio almacenamiento, y lo
   que cuentes ahí se borra al cerrar la última ventana de incógnito.
6. Regresa todo como estaba (o vuelve a descargar los archivos).

## Lo que no hace

- No sincroniza: lo guardado vive en tu navegador. Otra persona, u otro navegador, ve su propio contador.
- No es un contador de toda la gente que visita la página: para eso hace falta un servidor (como la API de H7 a H13).
- Solo guarda texto. Para listas u objetos, MDN propone convertirlos con `JSON.stringify()` antes de guardarlos.

## Fuentes

MDN: `Window.localStorage` (modificada el 12 de octubre de 2026), `Storage.getItem()` (26 de julio de 2024),
`Storage.setItem()` (19 de agosto de 2025), `Storage.removeItem()` (26 de julio de 2024), «Web Storage API» (22 de
febrero de 2025), «Using the Web Storage API» (26 de mayo de 2026) y `Number` (23 de noviembre de 2026). Chrome
DevTools: «View and edit local storage». Consultadas el 10 de diciembre de 2026. Ayemi no tiene relación con Mozilla
ni con Google.
