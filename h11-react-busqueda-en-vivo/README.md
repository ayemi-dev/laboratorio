# Busca mientras escribes: React con FTS5

Video de la serie **Desarrollo web** del Laboratorio Ayemi y continuación de
[Busca texto al instante en SQLite con FTS5](../h10-sqlite-fts5/) y de
[Conecta tu React a tu propia API](../h8-react-con-tu-api/).

## El caso

En el video anterior buscamos «sensor» entre veinte mil tareas falsas con FTS5, desde la terminal y con la palabra
completa. Ahora la búsqueda va en un campo de React y responde **mientras escribes**: al teclear «sensor pat», el total
baja letra por letra hasta 420 y arriba quedan las cinco más relevantes.

| Paso | Dónde | Qué pasa |
|---|---|---|
| 1. Los datos | `api/servidor.js` | Las mismas veinte mil tareas falsas de H10, en memoria, con su tabla virtual `buscador` (FTS5) |
| 2. Los prefijos | `aConsulta()` | Cada palabra va entre comillas y con asterisco: `sensor pat` se busca como `"sensor"* "pat"*` |
| 3. La ruta | `GET /buscar?q=` | Responde el total y las cinco más relevantes (`ORDER BY bm25(buscador)`) |
| 4. El campo | `App.jsx` | Campo controlado: `value` con el estado `texto` y `onChange` que lo cambia en cada letra |
| 5. El efecto | `useEffect(…, [texto])` | Cada vez que cambia `texto`, le pide a la API los resultados con `buscar(texto)` (`api.js`) |
| 6. Las respuestas viejas | `ignorar` | La limpieza del efecto pone `ignorar = true`: si una respuesta vieja llega tarde, ya no cambia la lista |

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

Abre `http://localhost:5173/` y escribe `sensor pat`. Al terminar verás «420 coincidencias» y cinco tareas «… el sensor
del patio». La guía completa, con cada parte explicada, los avisos y una práctica de cinco minutos, está en
[`comandos.md`](comandos.md).

## Los archivos

| Carpeta | Archivos |
|---|---|
| `api/` | [`servidor.js`](api/servidor.js) (la API) y [`package.json`](api/package.json) |
| `web/` | [`src/App.jsx`](web/src/App.jsx), [`src/api.js`](web/src/api.js), [`src/index.css`](web/src/index.css), [`src/main.jsx`](web/src/main.jsx), [`index.html`](web/index.html), [`vite.config.js`](web/vite.config.js), [`package.json`](web/package.json) y [`.env.ejemplo`](web/.env.ejemplo) |

Los datos son falsos: la API los arma combinando verbos, cosas y lugares por número de fila, sin azar.

## Programas y sitios

| Recurso | Enlace |
|---|---|
| FTS5: cadenas, prefijos y `bm25` | https://www.sqlite.org/fts5.html |
| Pedir datos con `useEffect` | https://react.dev/reference/react/useEffect |
| Campo controlado (`<input>`) | https://react.dev/reference/react-dom/components/input |
| `URLSearchParams.set` (MDN) | https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams/set |
| Peticiones simples de CORS (MDN) | https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS |
| Express 5: `req.query` | https://expressjs.com/en/5x/api/request |
| `node:sqlite` | https://nodejs.org/docs/latest-v26.x/api/sqlite.html |
| Video anterior: FTS5 | [`../h10-sqlite-fts5/`](../h10-sqlite-fts5/) |

Datos verificados el 1 de diciembre de 2026 en sqlite.org, react.dev, developer.mozilla.org, expressjs.com y
nodejs.org. Ayemi no tiene relación con el proyecto SQLite, React, Meta, Vite, Mozilla, OpenJS Foundation ni Express.

---
Código: MIT · Guía: CC BY-SA 4.0 · ¿Necesitas tu página o tu sistema a la medida? Lo construimos: https://ayemi.org/enlaces
