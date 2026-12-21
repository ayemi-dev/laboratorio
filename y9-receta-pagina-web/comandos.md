# Comandos · Receta: tu primera página web

Funciona igual en **Git Bash** (Windows) y en la **Terminal** de Mac y Linux. Cada comando va en su propia línea:
cópialo y pégalo tal cual. No necesitas instalar nada: un editor de texto y un navegador.

## 1. Saca los tazones (crea la carpeta y los tres archivos)

```bash
mkdir mi-receta
cd mi-receta
touch index.html estilos.css receta.js
```

`mkdir` crea la carpeta, `cd` entra en ella y `touch` crea los tres archivos vacíos.

## 2. Pon los ingredientes

Abre cada archivo con tu editor (VS Code, el Bloc de notas o el que tengas) y pega dentro el contenido del archivo con
el mismo nombre de esta carpeta:

| Pega esto | En tu archivo |
|---|---|
| [`index.html`](index.html) | `index.html` |
| [`estilos.css`](estilos.css) | `estilos.css` |
| [`receta.js`](receta.js) | `receta.js` |

Guarda los tres. Los nombres importan: `index.html` busca `estilos.css` y `receta.js` en su misma carpeta.

## 3. Al horno (ábrela en tu navegador)

Usa **solo el de tu sistema**:

En Windows, con Git Bash:

```bash
start index.html
```

En Mac:

```bash
open index.html
```

En Linux:

```bash
xdg-open index.html
```

También puedes dar doble clic a `index.html` desde tu explorador de archivos. Da clic en **Probar**: abajo aparece
«¡Provecho! Bocados: 1», y el número sube con cada clic. Eso lo hace `receta.js`.

## Practica en cinco minutos

Cambia una cosa, guarda y recarga la página en el navegador (F5, o Cmd + R en Mac):

1. **Sin la pizca:** en `estilos.css`, cambia `border-radius: 24px;` por `border-radius: 0;`. Las esquinas del plato
   quedan rectas.
2. **Otro sabor:** cambia `background: #F5A524;` del botón por `background: #3B4FE3;` y `color: #1A1D21;` por
   `color: white;`. El botón queda azul.
3. **Tu mensaje:** en `receta.js`, cambia `"¡Provecho! Bocados: "` por tu propio texto. No borres las comillas.

## Si algo no sale

- **La página se ve sin colores:** el archivo no se llama exactamente `estilos.css` o no está en la misma carpeta que
  `index.html`.
- **El botón no hace nada:** revisa que `receta.js` se llame así y esté en la misma carpeta. En el navegador, abre las
  herramientas de desarrollo (F12, o Cmd + Opción + I en Mac) y mira la pestaña **Console**: ahí sale el error con el
  número de línea.
- **Se ven letras raras en lugar de «¡» o «á»:** guarda los archivos con codificación **UTF-8** (en VS Code sale abajo
  a la derecha).
