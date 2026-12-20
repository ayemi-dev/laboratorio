# De esto… a esto. Solo CSS: una tarjeta de perfil en 41 líneas

Una página de HTML sin nada de estilo (letra de imprenta, un enlace azul subrayado, todo pegado a la izquierda) se
convierte en una tarjeta de perfil moderna **sin tocar el HTML**: solo con [`estilos.css`](estilos.css), **41 líneas**
de CSS escritas en 13 pasos.

El HTML ([`index.html`](index.html)) es el mismo al principio y al final: una foto con iniciales, un nombre, una frase y
un botón «Seguir». La plantilla usa «Tu nombre» y «TN» para que pongas los tuyos.

## Ábrela

1. Descarga `index.html` y `estilos.css` en la misma carpeta.
2. Abre `index.html` con doble clic: se ve en tu navegador.
3. Para ver la página fea del principio, borra (o comenta) la línea `<link rel="stylesheet" href="estilos.css">` de
   `index.html` y recarga.

## Los 13 pasos (los del video)

Cada paso agrega unas líneas al final de `estilos.css`. Recarga la página después de cada uno y mira qué cambia.

| Paso | Líneas | Qué cambia |
|---|---|---|
| 1 | 1 a 5 | `display: grid` y `place-items: center` en `body`: todo se va al centro de la pantalla |
| 2 | 6 | `font-family: system-ui`: la letra de la interfaz de tu sistema en lugar de la de imprenta |
| 3 | 7 y 8 | `linear-gradient()`: el fondo pasa de azul (arriba) a verde (abajo) |
| 4 | 9 a 12 | La foto: un cuadro de 96 × 96 con su propio degradado |
| 5 | 13 | `border-radius: 50%`: el cuadro se vuelve círculo |
| 6 | 14 a 18 | Las iniciales al centro del círculo, en blanco y más grandes |
| 7 | 19 a 22 | El enlace se vuelve botón: relleno, esquinas redondas y fondo oscuro |
| 8 | 23 a 25 | Letra blanca y sin subrayado |
| 9 | 26 a 32 | Sin márgenes en el título y la frase, y `gap: 12px`: el mismo espacio entre todo |
| 10 | 33 y 34 | Relleno y fondo blanco: nace la tarjeta |
| 11 | 35 | `border-radius: 24px`: esquinas redondas |
| 12 | 36 | `box-shadow`: una sombra que la hace flotar |
| 13 | 37 a 41 | `transition` y `:hover`: al pasar el ratón, la tarjeta sube 8 píxeles, suave |

## Cómo funciona

**Centrar con grid.** `display: grid` convierte a `body` en una rejilla, y `place-items: center` alinea su contenido al
centro en las dos direcciones. Con `min-height: 100vh`, `body` mide al menos lo alto de la ventana, así que la tarjeta
queda en medio también de arriba abajo. `margin: 0` quita el margen que el navegador le pone a `body`.

**El degradado.** `linear-gradient(#3b4fe3, #22c79b)` no lleva ángulo: por omisión va hacia abajo, del primer color al
segundo. La foto usa otro degradado igual, de un cian oscuro al azul: oscuro a propósito, para que las iniciales
blancas se lean bien (contraste de más de 4.5:1).

**El círculo.** `border-radius: 50%` en una caja cuadrada (96 × 96) redondea tanto las esquinas que queda un círculo.

**El espacio parejo.** La tarjeta también es una rejilla (`display: grid`), con `justify-items: center` para centrar cada
cosa y `gap: 12px` para dejar el mismo espacio entre la foto, el nombre, la frase y el botón. Por eso se le quitan los
márgenes a `h1` y `p`: si no, se sumarían al `gap`.

**La sombra.** `box-shadow: 0 20px 40px rgb(0 0 0 / .3)`: sin movimiento a los lados, 20 píxeles hacia abajo, 40 de
desenfoque y negro al 30 %.

**El movimiento.** `.perfil:hover` sube la tarjeta 8 píxeles con `transform: translateY(-8px)`, y `transition:
transform .3s` hace que ese cambio tarde 0.3 segundos en lugar de pasar de golpe (al subir y al bajar).

## Pruébalo

- **Otros colores:** cambia los dos colores del degradado de `body` (línea 7).
- **Más redonda:** cambia `24px` por `40px` en la línea 35.
- **Que suba más:** cambia `-8px` por `-16px` en la línea 40.
- **Tus datos:** cambia «TN», «Tu nombre» y la frase en `index.html`.

## Para tomar en cuenta

- **En el celular**, `:hover` no siempre se activa: MDN advierte que esta pseudoclase da problemas en pantallas táctiles.
  La tarjeta se ve igual de bien; solo no sube.
- `system-ui` toma la letra de la interfaz de cada sistema: en Windows, en un Mac o en un teléfono la tarjeta puede verse
  con letras un poco distintas.
- ¿Qué le cambiarías? Cuéntanos en los comentarios del video.

Verificado el 20 de diciembre de 2026 en MDN Web Docs (las fechas de cada página están en las fuentes del video). Todas
las propiedades que usa la tarjeta son Baseline «ampliamente disponibles».

---
Guía: CC BY-SA 4.0 · Código: MIT
