# Hosting gratis: ¿cuál es el mejor?

Pieza suelta del Laboratorio Ayemi. Viene de [GitHub Pages gratis y su letra chiquita](../a9-github-pages/).

**¿En qué tier lo pones tú? Comenta tu lista.**

## La pregunta

¿Dónde publico **gratis** mi página web estática (HTML, CSS y JavaScript, sin servidor)? Comparamos el plan gratuito de
cinco servicios con el mismo criterio: **tráfico incluido, compilaciones, dominios y uso comercial**. Cada letra sale
de un dato de su página oficial, no de gustos. No medimos velocidad, facilidad ni soporte.

## La tabla

| Tier | Servicio | Tráfico gratis | Compilaciones | Dominios propios | Uso comercial | Por qué esta letra |
|---|---|---|---|---|---|---|
| **S** | Cloudflare Pages | **Ilimitado** para archivos estáticos | 500 al mes, una a la vez | 100 por proyecto | No encontramos prohibición en sus términos | El único sin tope de tráfico estático |
| **A** | GitHub Pages | 100 GB al mes (límite suave) | 10 por hora (límite suave; no aplica con tu propio flujo de GitHub Actions) | Sí | **No** para negocio en línea, tienda ni software como servicio | Mucho tráfico, pero con ese freno y repositorio público en el plan gratis |
| **B** | Vercel | 100 GB al mes | 100 despliegues al día | 50 por proyecto | **No**: Hobby es solo para uso personal o no comercial | El mismo tráfico que GitHub Pages, con un freno más amplio |
| **B** | Netlify | 300 créditos al mes; 1 GB = 20 créditos: **15 GB como máximo** (cálculo nuestro) | Cada despliegue a producción gasta 15 créditos | Sí, con SSL | Sus términos de uso del sitio no lo mencionan | Tope duro: al agotar los créditos, **pausa todos tus sitios** hasta el mes siguiente |
| **C** | Render | 5 GB al mes | 500 minutos al mes | 2 | Ninguna página leída lo prohíbe | El menor tráfico; si te pasas sin método de pago, suspende tus servicios gratis |

**Notas:**

- Cloudflare hoy recomienda **Workers** para sitios estáticos nuevos; Pages sigue funcionando con los límites de arriba.
- Si tu cuenta de Netlify es de antes del 4 de septiembre de 2025, puedes tener el plan anterior (100 GB y 300 minutos).
- GitHub Pages: con GitHub Free, el repositorio tiene que ser público.
- Cloudflare no permite procesar ni recolectar datos de tarjetas en un sitio que usa sus servicios gratuitos.

## Pruébalo

[`comandos.md`](comandos.md): publica una carpeta en Cloudflare Pages con tres comandos, y cómo revisar tú mismo los
límites de cada servicio (cambian; revísalos antes de decidir).

## Fuentes oficiales

| Servicio | Enlace |
|---|---|
| GitHub Pages: límites y usos prohibidos | https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits |
| GitHub Pages: dominios propios | https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/about-custom-domains-and-github-pages |
| Cloudflare Pages: límites | https://developers.cloudflare.com/pages/platform/limits/ |
| Cloudflare Pages: solicitudes estáticas gratis e ilimitadas | https://developers.cloudflare.com/pages/functions/pricing/ |
| Netlify: precios | https://www.netlify.com/pricing/ |
| Netlify: créditos y lo que gasta cada cosa | https://docs.netlify.com/manage/billing/billing-for-credit-based-plans/credit-based-pricing-plans/ |
| Netlify: proyectos en pausa | https://docs.netlify.com/manage/billing/resume-paused-projects/ |
| Vercel: precios | https://vercel.com/pricing |
| Vercel: límites | https://vercel.com/docs/limits |
| Vercel: términos (plan Hobby) | https://vercel.com/legal/terms |
| Render: precios | https://render.com/pricing |
| Render: lo gratuito y sus límites | https://render.com/docs/free |
| Video anterior: GitHub Pages | [`../a9-github-pages/`](../a9-github-pages/) |

Datos verificados el 20 de diciembre de 2026 en las páginas oficiales. Ayemi no tiene relación con GitHub, Cloudflare,
Netlify, Vercel ni Render.

---
Código: MIT · Guía: CC BY-SA 4.0 · ¿Necesitas tu página o tu sistema a la medida? Lo construimos: https://ayemi.org/enlaces
