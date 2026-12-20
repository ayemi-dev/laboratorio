# Primeros pasos con las 5 herramientas

Guía del video «5 herramientas gratis para hacer tu web que parecen de pago». Sirve con cualquier página; si vienes de
la serie, usa la carpeta de tu tarjeta «Me gusta» ([`../w6-efecto-vidrio/`](../w6-efecto-vidrio/)), que ya tiene su
`index.html`. Datos verificados el 20 de diciembre de 2026.

## 1. Visual Studio Code: tu editor de código

Es gratis para uso personal y comercial
([FAQ oficial](https://code.visualstudio.com/docs/supporting/faq)) y se instala en Windows, macOS o Linux.

1. Descárgalo de https://code.visualstudio.com/download e instálalo.
2. Abre la carpeta de tu página desde la terminal, ya dentro de ella:

```bash
code .
```

Si la terminal no conoce `code`, abre la carpeta desde el menú **File → Open Folder** del editor.

## 2. GitHub Pages: tu página publicada

Hospeda sitios estáticos (HTML, CSS y JavaScript) directo desde un repositorio. El sitio publicado mide 1 GB como
máximo y tiene un ancho de banda *suave* de 100 GB al mes. **No se permite para un negocio o una tienda en línea**
([límites oficiales](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)).

1. En https://github.com/new crea un repositorio público llamado `mi-pagina`, sin README.
2. En la terminal, dentro de la carpeta de tu página (la que tiene `index.html`), corre estos seis comandos, uno por
   uno. Cambia `TU-USUARIO` por tu usuario de GitHub en el quinto:

```bash
git init
git add .
git commit -m "Mi primera página"
git branch -M main
git remote add origin https://github.com/TU-USUARIO/mi-pagina.git
git push -u origin main
```

   Si Git te pide tu nombre y correo antes del `commit`, configúralos una vez con
   `git config --global user.name "Tu nombre"` y `git config --global user.email "tu-correo@ejemplo.com"`.
3. En GitHub, en tu repositorio: **Settings** → en la sección «Code, planning, and automation» de la barra lateral,
   **Pages** → en «Build and deployment», «Source»: **Deploy from a branch** → rama `main`, carpeta `/ (root)` →
   **Save**.
4. Cuando termine la publicación, tu página queda en `https://TU-USUARIO.github.io/mi-pagina/`. GitHub Pages busca `index.html`,
   `index.md` o `README.md` como archivo de entrada.

## 3. Cloudflare Pages: otra forma de publicar desde tu repositorio

En el plan Free: 500 compilaciones al mes, una a la vez, hasta 20 000 archivos por sitio y 25 MiB por archivo
([límites oficiales](https://developers.cloudflare.com/pages/platform/limits/)).

**Antes de elegirla:** Cloudflare dice hoy «For new static sites and full-stack applications, start with Cloudflare
Workers.» ([documentación de Pages](https://developers.cloudflare.com/pages/)). Pages sigue funcionando y tiene plan
gratuito; para un sitio nuevo, revisa también Workers.

Con el repositorio del paso 2 ya en GitHub
([guía oficial](https://developers.cloudflare.com/pages/get-started/git-integration/)):

1. En el panel de Cloudflare, ve a **Workers & Pages**.
2. Elige **Create application** (si te lo pide).
3. Abajo, sigue el enlace para continuar a Cloudflare Pages (**Get started** o **Continue to Pages**) y elige
   **Import an existing Git repository**.
4. Elige **GitHub**, autoriza y selecciona `mi-pagina`. En las opciones de compilación sigue la
   [guía oficial](https://developers.cloudflare.com/pages/get-started/git-integration/), que explica cada campo.

El nombre del proyecto forma la dirección de tu sitio; por omisión es el de tu repositorio.

## 4. Google Fonts: tipografías para tu web

Todas sus fuentes tienen licencia abierta y se pueden usar en proyectos comerciales
([Google Fonts para desarrolladores](https://developers.google.com/fonts)). La mayoría usa la SIL Open Font License
1.1; algunas, Apache 2 o la Ubuntu Font License: **lee la licencia de cada fuente**
([repositorio oficial](https://github.com/google/fonts)).

1. En el `<head>` de tu `index.html`, agrega esta línea (pide la fuente Crimson Pro, el ejemplo de la
   [documentación oficial](https://developers.google.com/fonts/docs/css2)):

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Crimson+Pro&display=swap">
```

2. En tu CSS, úsala:

```css
body {
  font-family: "Crimson Pro", serif;
}
```

Para otra fuente, cambia `Crimson+Pro` por su nombre (los espacios van como `+`) y el nombre entre comillas del CSS.

## 5. Figma (plan Starter): diseña antes de programar

El plan Starter es gratis: un equipo con una carpeta y 3 archivos, borradores ilimitados e historial de versiones de
30 días ([planes de Figma](https://help.figma.com/hc/en-us/articles/360040328273-Figma-plans-and-features) y
[precios](https://www.figma.com/pricing/)).

1. Crea tu cuenta en https://www.figma.com/ y quédate en el plan Starter.
2. Los borradores son ilimitados y los archivos del equipo son 3: guarda los del equipo para lo que vas a
   compartir.
3. Diseña tu página a 1440 px de ancho y otra vez a 390 px, y luego pásala a HTML y CSS en VS Code.

> Sugerencia: el paso 3 es nuestra forma de trabajar, no una regla de Figma.

---
Guía: CC BY-SA 4.0 · Datos verificados el 20 de diciembre de 2026. Ayemi no tiene relación con Microsoft, GitHub,
Cloudflare, Google ni Figma.
