# Comandos · Rayos X a nuestra tarjeta

No necesitas instalar nada: solo un navegador actual (Chrome, Edge, Firefox o Safari). Los pasos con teclas están para
Windows y Linux; en Mac, `Ctrl` es `Cmd` y `Shift` es `Mayús`.

## 1. Abre la tarjeta

Descarga `tarjeta.html` y ábrelo con doble clic. Si prefieres la terminal, desde la carpeta donde lo guardaste:

En Windows (PowerShell o Git Bash):

```bash
start tarjeta.html
```

En Mac:

```bash
open tarjeta.html
```

En Linux:

```bash
xdg-open tarjeta.html
```

## 2. Apaga las capas una por una

Debajo de la tarjeta hay seis casillas. Quita una y mira qué cambia:

| Casilla | Qué desaparece |
|---|---|
| 1 · Aurora | Las tres luces del fondo que se mueven despacio |
| 2 · Cristal | El degradado de blanco: la tarjeta queda transparente |
| 3 · Borde | La línea de un píxel alrededor |
| 4 · Sombras | La línea de luz de arriba (por dentro) y la sombra de abajo |
| 5 · Marco de navegador | La barra con los tres puntos y su borde |
| 6 · Barra de cristal | El desenfoque de la barra de arriba |

Para ver la capa 6: con la casilla puesta, **baja la página** hasta que las casillas pasen por debajo de la barra; se
ven borrosas. Quita la casilla 6 y vuelve a bajar: se ven nítidas.

Pasa el puntero por la tarjeta: **la luz cian lo sigue** y el filo se enciende.

## 3. Mira las mismas reglas en ayemi.org

1. Abre https://ayemi.org/proyectos en Chrome.
2. Haz clic derecho sobre una tarjeta de proyecto y elige **Inspeccionar**.
3. En el panel **Elements**, sube hasta el `<li>` con la clase `luz-tarjeta`.
4. En el panel **Styles**, busca la regla `.luz-tarjeta`: ahí están `background`, `border` y `box-shadow`.
5. Quita la marca de cada propiedad (la casilla a su izquierda) y mira la tarjeta: es lo mismo que las casillas de
   `tarjeta.html`.
6. Para la barra de cristal: inspecciona la barra de arriba y busca `.luz-cristal`; quita la marca de
   `backdrop-filter`.

Atajo para abrir las herramientas de desarrollo:

```text
Ctrl+Shift+I
```

## 4. Cámbialo tú

Abre `tarjeta.html` en tu editor y cambia un valor a la vez; guarda y recarga el navegador (`F5`):

- En `--ay-cristal-fuerte`, cambia `0.06` por `0.3`: el cristal se vuelve lechoso.
- En `--ay-desenfoque`, cambia `20px` por `4px`: la barra apenas desenfoca.
- En `.luz-marco-barra > span:first-child`, cambia `70%` por `100%`: el punto queda cobre puro.
- En `@keyframes luz-deriva`, cambia `scale(1.12)` por `scale(1.6)`: la aurora respira más.

Si algo se rompe, vuelve a descargar `tarjeta.html`.
