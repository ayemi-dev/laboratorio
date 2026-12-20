# Comandos · Hosting gratis

Lo de la [tabla](README.md), en práctica: publica una página estática en **Cloudflare Pages** (el tier S) desde tu
terminal, y revisa tú mismo los límites de cada servicio.

## 1. Lo que necesitas

- Una cuenta gratuita de Cloudflare.
- Node.js con `npm` instalado (trae `npx`, que corre Wrangler sin instalarlo aparte).
- Una carpeta con tu página. Si no tienes una, crea la carpeta `mi-pagina` y dentro un archivo `index.html` con esto:

```html
<!doctype html>
<html lang="es">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Mi página</title>
  </head>
  <body>
    <h1>Hola desde Cloudflare Pages</h1>
  </body>
</html>
```

## 2. Publica con tres comandos

Desde la carpeta que **contiene** a `mi-pagina`, uno por uno:

```bash
npx wrangler login
npx wrangler pages project create mi-pagina
npx wrangler pages deploy mi-pagina
```

- `wrangler login` abre el navegador para que autorices a Wrangler con tu cuenta.
- `pages project create` crea el proyecto. Si te pregunta la rama de producción, escribe `main`.
- `pages deploy` sube la carpeta. Si te pregunta a qué proyecto, elige `mi-pagina`.

Tu página queda en `mi-pagina.pages.dev`. Si ese nombre ya lo usa alguien, Cloudflare le agrega unos caracteres al
azar; la dirección exacta sale al final del comando.

Para publicar cambios, edita tus archivos y vuelve a correr solo el último comando. Cada vez cuenta como una
compilación de las 500 al mes del plan gratuito.

**Nota:** Cloudflare hoy recomienda Workers para sitios estáticos nuevos. Si prefieres ese camino, su guía es
https://developers.cloudflare.com/workers/static-assets/ (los comandos son distintos).

## 3. Revisa los límites tú mismo

Los planes gratis cambian. Antes de decidir, abre la página oficial y busca estos datos:

| Servicio | Página | Busca |
|---|---|---|
| GitHub Pages | https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits | «bandwidth», «builds per hour» y la frase de usos prohibidos |
| Cloudflare Pages | https://developers.cloudflare.com/pages/platform/limits/ | «Builds per month» y «Custom domains» |
| Netlify | https://docs.netlify.com/manage/billing/billing-for-credit-based-plans/credit-based-pricing-plans/ | «Web Bandwidth» y cuántos créditos trae el plan Free |
| Vercel | https://vercel.com/docs/limits | «Hobby» y «Domains per Project» |
| Render | https://render.com/pricing | «bandwidth» y «Hobby» |

**Haz la cuenta de Netlify:** créditos del plan ÷ créditos por GB = GB de tráfico como máximo (hoy, 300 ÷ 20 = 15).

## 4. ¿Y tú?

¿En qué tier lo pones tú? Comenta tu lista.

Datos verificados el 20 de diciembre de 2026. Ayemi no tiene relación con ninguno de estos servicios.
