# De esto… a esto · paso a paso

Guía del video. Aquí no hay comandos de terminal: lo que se copia y pega tal cual son dos archivos,
[`index.html`](index.html) y [`estilos.css`](estilos.css). Solo necesitas un navegador.

## 1. Los pasos

1. Guarda index.html y estilos.css en la misma carpeta
2. Abre index.html con doble clic
3. Escribe estilos.css paso a paso y recarga

## 2. Empieza con la página fea

Abre `index.html` sin estilos: borra esta línea de `index.html` y recarga.

```html
<link rel="stylesheet" href="estilos.css">
```

Vuelve a ponerla y empieza con `estilos.css` vacío.

## 3. Las 29 declaraciones, una por una

| Línea | Declaración | Qué hace |
|---|---|---|
| 2 | `margin: 0;` | Quita el margen que el navegador le pone a `body` |
| 3 | `min-height: 100vh;` | `body` mide al menos lo alto de la ventana |
| 4 | `display: grid;` | `body` se vuelve una rejilla |
| 5 | `place-items: center;` | Centra el contenido en las dos direcciones |
| 6 | `font-family: system-ui;` | La letra de la interfaz de tu sistema |
| 7 | `background: linear-gradient(#3b4fe3, #22c79b);` | Fondo de azul a verde, hacia abajo |
| 10 | `width: 96px;` | La foto mide 96 píxeles de ancho |
| 11 | `height: 96px;` | … y 96 de alto: un cuadro |
| 12 | `background: linear-gradient(#0a7f98, #3b4fe3);` | Degradado de cian oscuro a azul en la foto |
| 13 | `border-radius: 50%;` | El cuadro se vuelve círculo |
| 14 | `display: grid;` | La foto también es una rejilla |
| 15 | `place-items: center;` | Las iniciales al centro del círculo |
| 16 | `color: #fff;` | Iniciales en blanco |
| 17 | `font-size: 32px;` | Iniciales más grandes |
| 20 | `padding: 12px 32px;` | Relleno del botón: 12 arriba y abajo, 32 a los lados |
| 21 | `border-radius: 12px;` | Esquinas redondas del botón |
| 22 | `background: #0e1217;` | Fondo oscuro del botón |
| 23 | `color: #fff;` | Letra blanca |
| 24 | `text-decoration: none;` | Sin subrayado |
| 27 | `margin: 0;` | Sin márgenes en el título y la frase |
| 30 | `display: grid;` | La tarjeta es una rejilla |
| 31 | `justify-items: center;` | Cada cosa, centrada |
| 32 | `gap: 12px;` | El mismo espacio entre todo |
| 33 | `padding: 32px 48px;` | Relleno de la tarjeta |
| 34 | `background: #fff;` | Fondo blanco: nace la tarjeta |
| 35 | `border-radius: 24px;` | Esquinas redondas |
| 36 | `box-shadow: 0 20px 40px rgb(0 0 0 / .3);` | Sombra suave hacia abajo |
| 37 | `transition: transform .3s;` | El movimiento tarda 0.3 segundos |
| 40 | `transform: translateY(-8px);` | Al pasar el ratón, sube 8 píxeles |

Las demás líneas son los selectores (`body {`, `.foto {`, `a {`, `h1, p {`, `.perfil {`, `.perfil:hover {`) y las llaves
que cierran.

## 4. Pruébalo

- Cambia `#3b4fe3` y `#22c79b` (línea 7) por tus colores.
- Cambia `-8px` por `-16px` (línea 40): la tarjeta sube el doble.
- ¿Qué le cambiarías? Cuéntanos en los comentarios del video.

---
Guía: CC BY-SA 4.0 · Código: MIT
