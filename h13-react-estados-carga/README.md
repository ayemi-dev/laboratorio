# Carga, error y vacío bien hechos en React

Video de la serie **Desarrollo web** del Laboratorio Ayemi y continuación de
[React nivel 2: trae datos de una API con useEffect](../h5-react-fetch/).

## El caso

En H5, la lista «Mis tareas» pidió sus datos con `fetch` y mostraba dos textos sueltos: «Cargando…» y «No se pudieron
cargar.». Bien hecha, una lista que pide datos tiene **cuatro caras**, y cada una se dibuja a propósito, en este orden:

| Cara | Cuándo | Qué se ve |
|---|---|---|
| 1. Carga | Mientras llega la respuesta | Un esqueleto: tres filas grises con la forma de las tareas, que pulsan (y se quedan quietas si pediste menos movimiento) |
| 2. Error | `fetch` falló o la API respondió con error | «No se pudieron cargar.» y un botón **Reintentar** |
| 3. Vacía | La API respondió bien, con cero tareas | «Aún no hay tareas.» (no es un error) |
| 4. Datos | La API respondió con tareas | La lista |

## Córrelo

Necesitas Node.js 26 y dos terminales (en Windows, Git Bash). En `api`:

```bash
npm install
npm start
```

En `web`:

```bash
cp .env.ejemplo .env
npm install
npm run dev
```

Abre `http://localhost:5173/`. Verás «Mis tareas» y el esqueleto un segundo y medio; luego, las cinco tareas. La API
espera ese segundo y medio **a propósito**, para que la carga se alcance a ver: en tu computadora respondería casi al
instante. La guía completa, con cada cara explicada, los avisos y una práctica de cinco minutos (la API apagada, vacía
y con menos movimiento), está en [`comandos.md`](comandos.md).

## Los archivos

| Carpeta | Archivos |
|---|---|
| `api/` | [`servidor.js`](api/servidor.js) (la API) y [`package.json`](api/package.json) |
| `web/` | [`src/App.jsx`](web/src/App.jsx), [`src/Caras.jsx`](web/src/Caras.jsx), [`src/api.js`](web/src/api.js), [`src/index.css`](web/src/index.css), [`src/main.jsx`](web/src/main.jsx), [`index.html`](web/index.html), [`vite.config.js`](web/vite.config.js), [`package.json`](web/package.json) y [`.env.ejemplo`](web/.env.ejemplo) |

Las tareas son datos falsos de práctica, escritos en `servidor.js`.

## Programas y sitios

| Recurso | Enlace |
|---|---|
| Renderizado condicional | https://react.dev/learn/conditional-rendering |
| Pedir datos con `useEffect` | https://react.dev/reference/react/useEffect |
| `fetch` (MDN) | https://developer.mozilla.org/en-US/docs/Web/API/Window/fetch |
| `Response.ok` (MDN) | https://developer.mozilla.org/en-US/docs/Web/API/Response/ok |
| `prefers-reduced-motion` (MDN) | https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion |
| `aria-busy` (MDN) | https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-busy |
| Video anterior: `fetch` en React | [`../h5-react-fetch/`](../h5-react-fetch/) |

Datos verificados el 1 de diciembre de 2026 en react.dev y developer.mozilla.org. Ayemi no tiene relación con React,
Meta, Vite, Mozilla, OpenJS Foundation ni Express.

---
Código: MIT · Guía: CC BY-SA 4.0 · ¿Necesitas tu página o tu sistema a la medida? Lo construimos: https://ayemi.org/enlaces
