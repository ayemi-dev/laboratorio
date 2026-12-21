# Receta: tu primera página web

Video del Laboratorio Ayemi contado como **programa de cocina**: tres tazones (HTML, CSS y JavaScript), una batidora,
un horno y, al final, una página real servida en un plato. Aquí está la receta completa para que la cocines tú.

## Los ingredientes

Es una **comparación** para entenderlo, no una definición oficial. Lo que sí es oficial va entre comillas, de MDN:

| Tazón | Para qué sirve | Lo que dice MDN |
|---|---|---|
| **HTML** | La estructura: qué hay en la página | HTML «is the code that is used to structure a web page and its content» |
| **CSS** | El sabor: cómo se ve | CSS «is the code that styles web content» |
| **JavaScript** | Que reaccione: qué hace | JavaScript «is a programming language that adds interactivity to websites» |

MDN llama a las tres «the layer cake of standard web technologies»: un pastel de tres capas, y JavaScript es la tercera.

## Las cantidades del video, en el código real

Las cantidades son de broma; las líneas de código son las de los archivos de esta carpeta.

| En el video | La línea real | Archivo |
|---|---|---|
| 1 taza de `<h1>` | `<h1>¡Hola, mundo!</h1>` | [`index.html`](index.html) |
| 2 cucharadas de `<p>` | `<p>Mi primera página web, recién salida del horno.</p>` y `<p id="mensaje"></p>` | [`index.html`](index.html) |
| 1 `<button>` entero | `<button id="boton">Probar</button>` | [`index.html`](index.html) |
| Una pizca de `border-radius` | `border-radius: 24px;` | [`estilos.css`](estilos.css) |
| Un chorrito de `box-shadow` | `box-shadow: 0 12px 30px rgba(0, 0, 0, 0.18);` | [`estilos.css`](estilos.css) |
| Una gota de JavaScript | `boton.addEventListener("click", () => {` | [`receta.js`](receta.js) |

Qué hace cada una, según MDN:

- **`<h1>`** es el título más importante: «`<h1>` is the highest section level». Lo normal es uno por página.
- **`<p>`** es un párrafo: «The `<p>` HTML element represents a paragraph.»
- **`<button>`** es un botón: «an interactive element activated by a user with a mouse, keyboard, finger…».
- **`border-radius`** redondea las esquinas: «rounds the corners of an element's outer border edge».
- **`box-shadow`** pone sombra: «adds shadow effects around an element's frame».
- **`addEventListener`** prepara una función que se ejecuta cuando pasa algo (aquí, el clic): «sets up a function that
  will be called whenever the specified event is delivered to the target».

## Cómo se juntan los tres tazones

`index.html` es el tazón grande. Dentro de él, dos líneas traen a los otros dos:

```html
<link rel="stylesheet" href="estilos.css">
<script src="receta.js"></script>
```

- `<link rel="stylesheet">` va en el `<head>` y trae el CSS (MDN: «To link an external stylesheet, you'd include a
  `<link>` element inside your `<head>`»).
- `<script src>` trae el JavaScript (MDN: el elemento `<script>` «is used to embed executable code or data; this is
  typically used to embed or refer to JavaScript code»). Va al final del `<body>` para que el botón ya exista cuando el
  código lo busque.

## Pruébalo

En [`comandos.md`](comandos.md) están los pasos: crear la carpeta, pegar los tres archivos y abrir la página en tu
navegador. No necesitas instalar nada: un editor de texto y un navegador.

## Archivos

| Archivo | Para qué |
|---|---|
| [`index.html`](index.html) | La estructura: título, párrafos y botón |
| [`estilos.css`](estilos.css) | El sabor: colores, esquinas redondas y sombra |
| [`receta.js`](receta.js) | Que reaccione: cuenta los clics en el botón |
| [`comandos.md`](comandos.md) | Paso a paso para cocinarla y tres cambios para practicar |

## Fuentes

| Recurso | Enlace |
|---|---|
| MDN · Your first website | https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Your_first_website |
| MDN · What is JavaScript? | https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/What_is_JavaScript |
| MDN · `<h1>`–`<h6>` | https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/Heading_Elements |
| MDN · `<p>` | https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/p |
| MDN · `<button>` | https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/button |
| MDN · `border-radius` | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/border-radius |
| MDN · `box-shadow` | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/box-shadow |
| MDN · `addEventListener()` | https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener |
| MDN · `<link>` | https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/link |
| MDN · `<script>` | https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script |
| MDN en español · Aprende desarrollo web | https://developer.mozilla.org/es/docs/Learn_web_development |

Datos verificados el 21 de diciembre de 2026 en MDN Web Docs. La página se probó ese día en Google Chrome: el botón
cuenta los clics. Ayemi no tiene relación con Mozilla ni con Google.

---
Guía: CC BY-SA 4.0 · ¿Quieres tu página o tu sistema a la medida? Lo construimos: https://ayemi.org/enlaces
