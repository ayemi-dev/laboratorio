# Los tres pilares de la web · la tarjeta, capa por capa

No hay comandos que teclear: la tarjeta son tres archivos de texto que el navegador abre directo. Guárdalos en una misma
carpeta (por ejemplo `tarjeta`) y abre `index.html` con doble clic.

## 1. HTML: la estructura (`index.html`)

HTML define el significado y la estructura del contenido; el aspecto le toca a CSS y el comportamiento, a JavaScript.

| Renglón | Qué hace |
|---|---|
| `<!doctype html>` y `<html lang="es">` | Avisan que es una página HTML y que está en español |
| `<meta charset="utf-8">` | Para que los acentos se vean bien |
| `<meta name="viewport" …>` | Para que en el celular se vea a su tamaño, sin achicarse |
| `<link rel="stylesheet" href="estilos.css">` | Conecta la hoja de estilos: **aquí entra el CSS** |
| `<article class="tarjeta">` | La tarjeta; la clase `tarjeta` es el nombre con el que la busca el CSS |
| `<h2>` y `<p>` | El título y el párrafo |
| `<button id="boton">` | El botón: un elemento que se activa con el ratón, el teclado o el dedo |
| `<span id="cuenta">0</span>` | Un contenedor sin significado propio, solo para poder cambiar el número |
| `<script src="me-gusta.js"></script>` | Conecta el JavaScript: **aquí entra el comportamiento**. Va al final, después de la tarjeta |

## 2. CSS: el estilo (`estilos.css`)

CSS describe cómo se presenta el HTML. Cada regla dice **a quién** (antes de la llave) y **cómo** (adentro).

| Regla | Qué cambia |
|---|---|
| `body { … }` | Toda la página: sin margen, con 16 px de aire, fondo gris muy claro, texto casi negro y la letra del sistema |
| `h2, p { margin: 0 0 12px; }` | El título y el párrafo, con 12 px de espacio abajo |
| `.tarjeta { … }` | La tarjeta (el punto quiere decir «la clase»): 20 px de aire, esquinas de 16 px y fondo blanco |
| `button { … }` | El botón: aire, sin borde, esquinas en píldora (`99px`), fondo cian y la misma letra que el resto (`font: inherit`) |

Los colores son los de la paleta de Ayemi; cámbialos por los tuyos.

## 3. JavaScript: el comportamiento (`me-gusta.js`)

| Renglón | Qué hace |
|---|---|
| `document.querySelector("#boton")` | Busca en la página el elemento con `id="boton"` (el `#` quiere decir «id») |
| `document.querySelector("#cuenta")` | Busca el número |
| `let total = 0;` | Una variable que guarda la cuenta |
| `boton.addEventListener("click", () => { … });` | Deja una función que corre **cada vez** que llega un clic al botón |
| `total = total + 1;` | Suma uno |
| `cuenta.textContent = total;` | Cambia el texto del número en la página |

El número vive en la memoria de la página: si recargas, vuelve a 0.

## 4. Practica en cinco minutos: quita y pon capas

Trabaja en una **copia** de la carpeta. Después de cada cambio, guarda y recarga la página (`F5`, o `Cmd+R` en Mac).

1. **Sin JavaScript:** borra el renglón `<script src="me-gusta.js"></script>`. La tarjeta se ve igual, pero el botón ya
   no cuenta. Vuelve a ponerlo.
2. **Sin CSS:** borra los dos renglones del `<link …>`. Vuelve la letra con serifa y el botón gris del navegador: eso es
   HTML solo. Vuelve a ponerlos.
3. **Cambia el estilo:** en `.tarjeta`, cambia `border-radius: 16px;` por `border-radius: 0;`. Las esquinas quedan
   rectas; el HTML no se tocó.
4. **Cambia el comportamiento:** en `me-gusta.js`, cambia `total = total + 1;` por `total = total + 2;`. Ahora cuenta
   de dos en dos; ni el HTML ni el CSS se tocaron.
5. **Cambia la estructura:** en `index.html`, cambia `Mi primera página` por el título que quieras. Lo demás sigue
   funcionando igual.

Si algo deja de verse, revisa que los tres archivos estén en la misma carpeta y que los nombres sean exactos
(`estilos.css`, `me-gusta.js`).

Fuentes: MDN Web Docs, consultadas el 2 de diciembre de 2026: HTML (`https://developer.mozilla.org/en-US/docs/Web/HTML`),
CSS (`https://developer.mozilla.org/en-US/docs/Web/CSS`), ¿Qué es JavaScript?
(`https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/What_is_JavaScript`), `<link>`,
`<script>`, `<button>`, `<span>` (`https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/`),
`querySelector` (`https://developer.mozilla.org/en-US/docs/Web/API/Document/querySelector`), `addEventListener`
(`https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener`), el evento `click`
(`https://developer.mozilla.org/en-US/docs/Web/API/Element/click_event`) y `textContent`
(`https://developer.mozilla.org/en-US/docs/Web/API/Node/textContent`).
