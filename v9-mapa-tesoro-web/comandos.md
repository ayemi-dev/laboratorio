# Comandos · El mapa para programar web

Una práctica de cinco minutos por parada del mapa. Al terminar las paradas 1 a 3 tienes una página; en la 4 la guardas
con Git; en la 5 tu código le habla a una API, y en la 6 la pones en línea. Cada comando va en su propio renglón:
cópialo y pégalo tal cual.

- **Windows:** usa **Git Bash** (viene con Git, de https://git-scm.com/).
- **Mac y Linux:** usa la Terminal.
- Necesitas un editor de texto (el que uses) y un navegador.

## 0. Tu campamento

```bash
mkdir mi-primer-proyecto
cd mi-primer-proyecto
```

## 1. Isla HTML: la estructura

Con tu editor, crea en esa carpeta un archivo llamado `index.html` con esto:

```html
<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Mi primer proyecto</title>
</head>
<body>
  <h1>¡Hola, mundo!</h1>
  <p>Mi primer proyecto en línea.</p>
</body>
</html>
```

Ábrelo con doble clic: tu navegador muestra el título grande y el párrafo. `<h1>` es el título principal y `<p>` un
párrafo: eso es **la estructura**.

## 2. Puente CSS: el estilo

Dentro de `<head>`, antes de `</head>`, agrega:

```html
<style>
  h1 { color: teal; }
</style>
```

Guarda y recarga el navegador: el título se pinta de color verde azulado (`teal` es un nombre de color de CSS). Cambia
`teal` por `tomato` o `navy` y recarga.

## 3. Bosque JavaScript: la interacción

Dentro de `<body>`, antes de `</body>`, agrega:

```html
<button onclick="alert('¡Hola!')">Saluda</button>
```

Recarga y haz clic en **Saluda**: sale un aviso con «¡Hola!». Tu página ya **responde a tus clics**. Compara tu archivo
con [`index.html`](index.html) de esta guía: deben quedar iguales.

## 4. Montaña Git: guarda tu primera versión

Si es tu primera vez con Git, dile quién eres (una sola vez por computadora; pon tu nombre y tu correo):

```bash
git config --global user.name "Tu Nombre"
git config --global user.email "tu-correo@ejemplo.com"
```

Luego, en la carpeta del proyecto:

```bash
git init
git add index.html
git commit -m "Mi primera página"
git log --oneline
```

`git log --oneline` muestra un renglón con un código corto y «Mi primera página»: **tu primer campamento**. Cambia el
color del título, guarda y repite:

```bash
git add index.html
git commit -m "Otro color"
git log --oneline
```

Ahora hay dos renglones: dos versiones guardadas a las que puedes regresar.

## 5. Cueva de las API: tu código habla con otro programa

En tu navegador, con tu página abierta, abre las herramientas de desarrollo (**F12**, o clic derecho y «Inspeccionar»),
ve a la pestaña **Console** y pega:

```js
fetch("https://api.github.com/zen").then(r => r.text()).then(console.log)
```

Tu página le pide algo a la API de GitHub y en la consola aparece **una frase al azar** («Get a random sentence from the
Zen of GitHub», dice su documentación). Corre la línea otra vez: cambia la frase. También desde la terminal:

```bash
curl https://api.github.com/zen
```

> Si el navegador te avisa que pegues código solo si lo entiendes, es normal: escribe lo que te pida para permitirlo.
> No pegues en la consola código que no entiendas.

## 6. El cofre: tu proyecto en línea

1. Crea un repositorio **público** en GitHub con el nombre que quieras (por ejemplo, `mi-primer-proyecto`).
2. Sube tu carpeta con los comandos que GitHub te muestra al crear el repositorio (los de «push an existing repository
   from the command line»).
3. En el repositorio: **Settings**, luego **Pages**; en «Build and deployment», elige **Deploy from a branch**, la rama
   `main` (o `master`), la carpeta `/ (root)` y **Save**.
4. Espera: GitHub avisa que puede tardar hasta 10 minutos. Tu página queda en
   `https://tu-usuario.github.io/mi-primer-proyecto/`.

Los pasos completos, con capturas, están en el [inicio rápido de GitHub Pages](https://docs.github.com/en/pages/quickstart).

## Avisos

- Nunca subas contraseñas ni llaves a un repositorio público.
- Si `git commit` responde «Please tell me who you are», te faltó el paso de `git config` de la parada 4.
- Si `curl` no existe en tu sistema, usa solo la versión del navegador.

---
Recursos verificados el 23 de diciembre de 2026 en MDN Web Docs, git-scm.com y GitHub Docs. Ayemi no tiene relación con
Mozilla, el proyecto Git ni GitHub. Guía: CC BY-SA 4.0.
