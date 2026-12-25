# Comandos · Pura luz

No necesitas instalar nada: solo un navegador actual (Chrome, Edge, Firefox o Safari). Los pasos con teclas están para
Windows y Linux; en Mac, `Ctrl` es `Cmd` y `Shift` es `Mayús`.

## 1. Abre la página de los efectos

Descarga `luz.html` y ábrelo con doble clic. Si prefieres la terminal, desde la carpeta donde lo guardaste:

En Windows (PowerShell o Git Bash):

```bash
start luz.html
```

En Mac:

```bash
open luz.html
```

En Linux:

```bash
xdg-open luz.html
```

## 2. Prueba cada efecto

| Qué haces | Qué ves |
|---|---|
| Esperas unos segundos | La aurora deriva (1), el borde de la barra de órdenes gira (4) |
| Marcas «Aurora ×8» | La aurora se mueve ocho veces más rápido, como en el video |
| Marcas «Grano ×10» | El grano (3) se ve; normalmente está al 3.5 % y casi no se nota |
| Bajas la página | El texto pasa debajo de la barra de arriba y se desenfoca (5) |
| Marcas «Quitar el desenfoque de la barra» | La misma barra sin `backdrop-filter`: el texto se lee nítido detrás |
| Pasas el puntero por la tarjeta | El foco de luz te sigue (6) y el filo se enciende donde estás (7) |
| Pasas el puntero por el botón | Cruza el destello (8) en 800 ms |

## 3. Encuentra los mismos efectos en ayemi.org

1. Abre https://ayemi.org en Chrome.
2. Abre las herramientas de desarrollo con `F12` (o `Ctrl` + `Shift` + `I`).
3. Abre el buscador de elementos con `Ctrl` + `Shift` + `C` y haz clic en la luz de la portada.
4. En el panel «Elements», busca con `Ctrl` + `F` cada clase:

```text
luz-aurora
luz-horizonte
luz-grano
luz-orden
luz-cristal
```

5. Para las tarjetas, abre https://ayemi.org/proyectos y busca:

```text
luz-tarjeta
```

6. Selecciona el elemento y mira sus reglas en el panel «Styles». Apaga una propiedad con su casilla para ver qué hace.

## 4. Mira la aurora más lento o más rápido

En las herramientas de desarrollo, abre el panel de animaciones: `Ctrl` + `Shift` + `P`, escribe `Animations` y pulsa
`Enter`. Desde ahí puedes pausar la aurora o cambiar su velocidad al 25 % o al 10 %.

---

Laboratorio Ayemi · ayemi.org
