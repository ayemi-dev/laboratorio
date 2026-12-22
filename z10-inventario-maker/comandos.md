# El primer paso con cada herramienta

Guía del video «Abre los cofres: 8 herramientas gratis para hacer webs». Los comandos van uno por renglón y funcionan
en la terminal de Visual Studio Code, en Git Bash o en PowerShell. Datos verificados el 22 de diciembre de 2026.

## Legendaria · Visual Studio Code: tu editor de código

1. Descárgalo de https://code.visualstudio.com/download e instálalo (Windows, macOS o Linux).
2. Crea la carpeta de tu proyecto y ábrela en el editor:

```bash
mkdir mi-inventario
cd mi-inventario
code .
```

Si la terminal no conoce `code`, abre la carpeta desde el menú **File → Open Folder** del editor.

## Legendaria · Git: el historial de tu código

1. Descárgalo de https://git-scm.com/ e instálalo. Comprueba que quedó:

```bash
git --version
```

2. La primera vez, dile a Git tu nombre y tu correo (van en cada commit):

```bash
git config --global user.name "Tu nombre"
git config --global user.email "tu-correo@ejemplo.com"
```

3. Dentro de `mi-inventario`, empieza el historial:

```bash
git init
```

## Épica · Node.js: JavaScript fuera del navegador

1. Descarga la versión **LTS** de https://nodejs.org/en e instálala. Comprueba que quedó:

```bash
node --version
```

2. Corre tu primera línea de JavaScript fuera del navegador:

```bash
node -e "console.log('Hola desde Node.js')"
```

## Épica · Chrome DevTools: inspecciona y depura páginas

Ya viene dentro de Chrome. Abre cualquier página y usa el atajo
([atajos oficiales](https://developer.chrome.com/docs/devtools/open)):

| Para abrir | Windows o Linux | Mac |
|---|---|---|
| El último panel que usaste | `F12` o `Ctrl + Shift + I` | `Fn + F12` o `Cmd + Option + I` |
| La consola | `Ctrl + Shift + J` | en la [tabla oficial](https://developer.chrome.com/docs/devtools/open) |
| Inspeccionar un elemento | `Ctrl + Shift + C` | en la [tabla oficial](https://developer.chrome.com/docs/devtools/open) |

## Común · Inkscape: diseña logos e íconos

1. Descárgalo de https://inkscape.org/ e instálalo.
2. Dibuja un ícono sencillo (un círculo con una letra basta).
3. Guárdalo en la carpeta `mi-inventario` como `logo.svg` con **File → Save As…** y el tipo **Plain SVG**: queda un
   archivo más limpio para la web.

## Común · Google Fonts: tipografías para tu web

Todas sus fuentes tienen licencia abierta y se pueden usar en proyectos comerciales; aun así, **lee la licencia de
cada fuente** ([repositorio oficial](https://github.com/google/fonts)). Se pide con una línea en el `<head>` de tu
página (el ejemplo de la [documentación oficial](https://developers.google.com/fonts/docs/css2) usa Crimson Pro):

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Crimson+Pro&display=swap">
```

## Rara · GitHub Pages y Cloudflare Pages: publica tu sitio

Los pasos completos para publicar con cualquiera de las dos están en
[`../x1-herramientas-web-gratis/comandos.md`](../x1-herramientas-web-gratis/comandos.md). Antes de elegir:

- **GitHub Pages:** con la cuenta gratuita, el repositorio debe ser público; el sitio publicado mide 1 GB como máximo
  y no se permite para una tienda o un negocio en línea.
- **Cloudflare Pages:** plan Free con 500 compilaciones al mes. Cloudflare recomienda hoy Workers para sitios nuevos.

## Ejercicio: las ocho juntas

1. En `mi-inventario` (paso de Visual Studio Code), crea `index.html` con esto:

```html
<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Mi inventario</title>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Crimson+Pro&display=swap">
  <style>
    body { font-family: "Crimson Pro", serif; text-align: center; padding: 2rem; }
    img { width: 160px; }
  </style>
</head>
<body>
  <img src="logo.svg" alt="Mi logo">
  <h1>Mi inventario de herramientas</h1>
  <p>Hecho con 8 herramientas gratis.</p>
</body>
</html>
```

2. Pon tu `logo.svg` de Inkscape en la misma carpeta y abre `index.html` en Chrome.
3. Abre DevTools (`F12`) y cambia el color del `h1` en el panel **Elements**: así pruebas antes de tocar el archivo.
4. Comprueba que Node.js está listo para lo que sigue en la serie:

```bash
node --version
```

5. Guarda el primer punto de tu historial con Git:

```bash
git add index.html logo.svg
git commit -m "Agrega mi inventario"
```

6. Publícalo con GitHub Pages o Cloudflare Pages siguiendo la guía de X1.

---
Guía: CC BY-SA 4.0 · Datos verificados el 22 de diciembre de 2026. Los nombres son marcas de sus dueños; Ayemi no tiene
relación con ellos.
