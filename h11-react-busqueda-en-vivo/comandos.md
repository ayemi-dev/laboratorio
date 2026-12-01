# Busca mientras escribes: React con FTS5 · la guía del video

## 1. Lo que necesitas

- **Node.js 26** (https://nodejs.org/). Trae SQLite con FTS5 en `node:sqlite`. Comprueba la versión:

  ```bash
  node --version
  ```

- Esta carpeta, con `api/` (la API) y `web/` (la app de React con Vite).
- curl, para probar la API sin la app. Viene en Git Bash, en la Terminal de Mac y en casi todas las de Linux.

**En Windows, usa Git Bash:** los comandos de esta guía se copian tal cual.

## 2. Córrela en dos terminales

**Terminal 1, la API** (desde `api`):

```bash
npm install
npm start
```

Verás `API en el puerto 3000`. Al arrancar, la API arma en memoria las veinte mil tareas falsas y su buscador FTS5:
cada arranque empieza igual.

**Terminal 2, la app** (desde `web`). Primero crea `.env` a partir del ejemplo; su único renglón es la dirección de
tu API (`VITE_API_URL=http://localhost:3000`):

```bash
cp .env.ejemplo .env
npm install
npm run dev
```

Abre `http://localhost:5173/`. Verás «Buscar tareas», el campo y «0 coincidencias». Escribe `sensor pat`, letra por
letra.

## 3. Lo que pasa en cada letra

Esto es lo que respondió la API al escribir «sensor pat» (el `total` de cada respuesta):

```text
s           8492
se          5455
sen         5455
sens        5455
senso       5455
sensor      5455
sensor      5455   (con el espacio)
sensor p    2027
sensor pa    755
sensor pat   420
```

- Con «s», el asterisco encuentra todo lo que empieza con «s»: «sensor», «Soldar», «sótano».
- Con «se» ya solo queda «sensor»: 5455 tareas, las mismas de H10.
- Con el espacio empieza otra palabra: las dos deben aparecer. «sensor p» encuentra «patio», «portón», «Probar»,
  «pantalla», «placa»…; «sensor pat», solo «patio»: 420.

Al final, las cinco más relevantes:

```text
Calibrar el sensor del patio
Probar el sensor del patio
Soldar el sensor del patio
Medir el sensor del patio
Revisar el sensor del patio
```

Empatan (son igual de cortas y tienen las mismas palabras); el orden entre ellas puede cambiar.

También puedes preguntarle directo a la API, sin la app:

```bash
curl "localhost:3000/buscar?q=sensor%20pat"
```

Responde un JSON con `"total": 420` y las cinco `tareas`, cada una con su `id` y su `texto`. `%20` es el espacio
escrito dentro de una dirección.

## 4. Cada parte del código

**La API (`api/servidor.js`)**

| Parte | Qué hace |
|---|---|
| `new Database(':memory:')` | La base vive en memoria: nada se guarda en disco |
| `verbos`, `cosas`, `lugares`, `notas` | Los datos falsos de H10. Cada tarea combina uno de cada lista según su número de fila |
| `CREATE VIRTUAL TABLE buscador USING fts5(texto)` | La tabla de búsqueda de H10. Se llena con `INSERT INTO buscador (rowid, texto) SELECT id, texto FROM tareas`, así cada resultado conserva el `id` de su tarea |
| `aConsulta(q)` | Convierte lo que escribiste en una consulta de FTS5. `sensor pat` queda `"sensor"* "pat"*` |
| `.match(/[\p{L}\p{N}]+/gu)` | Toma solo letras (con o sin acento) y números. Signos, comillas y guiones se quedan fuera. La bandera `u` hace que `\p{…}` funcione |
| `` `"${p}"*` `` | Cada palabra entre comillas dobles (para FTS5 es una cadena, no un operador) y con `*` **afuera** de las comillas: la última palabra se vuelve prefijo. Un `*` dentro de las comillas no funcionaría igual |
| `.join(' ')` | Dos palabras separadas por espacio: FTS5 pide que aparezcan las dos (un `AND` implícito) |
| `WHERE buscador MATCH ?` | La consulta va aparte, en el `?`: lo que escribes nunca se pega al SQL |
| `ORDER BY bm25(buscador)` y `LIMIT 5` | Las cinco que mejor coinciden. Con `bm25`, mientras mejor coincide, más chico el número |
| `contar` | `count(*)` con el mismo `MATCH`: el total que se ve en la app |
| `res.set('Access-Control-Allow-Origin', ORIGEN)` | El CORS de H8, más corto: este `GET` no lleva encabezados propios, es una petición «simple» y el navegador no hace consulta previa. No hacen falta `Access-Control-Allow-Headers` ni `OPTIONS` |
| `app.get('/buscar', …)` | Lee `req.query.q`. Si no queda ninguna palabra (campo vacío, solo espacios o signos), responde `{ total: 0, tareas: [] }` sin consultar |
| `app.set('json spaces', 2)` | Ordena el JSON para que se lea bien con `curl` |

**La app (`web/src/`)**

| Parte | Qué hace |
|---|---|
| `api.js` → `new URL(...)` y `url.searchParams.set('q', texto)` | Arma la dirección `…/buscar?q=sensor+pat`. `set` se encarga de escribir bien espacios, acentos y signos |
| `fetch(url)` y `res.ok` | Pide la búsqueda. Si la API responde con error, lanza uno |
| `useState('')` para `texto` | Lo que hay en el campo. También `total`, `tareas` y `error` son estados |
| `value={texto}` y `onChange` | Campo controlado: React muestra `texto` y `setTexto(e.target.value)` lo cambia en cada letra. Sin `onChange`, no podrías escribir |
| `useEffect(…, [texto])` | El efecto depende de `texto`: cada vez que cambia, React corre primero la limpieza del efecto anterior y luego el efecto nuevo, que llama a `buscar(texto)` |
| `let ignorar = false;` y `ignorar = true;` | La bandera de H5 y H8. Las respuestas pueden llegar en otro orden: si llega la de «sensor p» después de la de «sensor pat», la limpieza ya la marcó y no cambia la lista |
| `{error ? … : …}` | Si la API no responde, la app dice «No se pudo buscar.» |
| `key={t.id}` | El `id` de cada tarea (el `rowid` del buscador): hay textos repetidos, pero ningún `id` se repite |

## 5. Lo que conviene recordar

- **Sin asterisco, una palabra a medias no encuentra nada.** FTS5 busca palabras completas: `MATCH 'sens'` da 0, y
  `"sens"*` da 5455.
- **Nunca pegues lo que escribe la persona dentro del SQL.** Va en el `?`. Y en FTS5, además, entre comillas: si no,
  un `-`, un `"` o la palabra `OR` cambian la consulta o dan error.
- **Cada letra es una petición.** Aquí la base está en memoria y responde rápido. Con una API lejana o una base grande,
  conviene esperar un momento a que la persona deje de escribir antes de pedir (una «pausa» o *debounce*); la bandera
  `ignorar` sigue haciendo falta.
- **El buscador no se actualiza solo.** Se llena al arrancar. Si agregas tareas, insértalas también en `buscador`.
- **Una variable `VITE_` no es secreta.** Termina en el código que descarga el navegador: ahí van URL, nunca claves.
- **Si Vite arranca en otro puerto** (lo dice al arrancar), el origen cambia y la API lo bloquea: cierra lo que usa el
  5173 o cambia `ORIGEN` en `servidor.js`.

## 6. Practica en cinco minutos

Con la API y la app corriendo:

1. **Pregúntale a la API con media palabra.** Desde cualquier carpeta:

   ```bash
   curl "localhost:3000/buscar?q=sens"
   ```

   `"total": 5455`: «sens» ya encuentra «sensor».

2. **Sin acentos.** En la app, borra el campo y escribe `bomba sot`. Verás 140 coincidencias, todas «… la bomba del
   sótano»: FTS5 quita los acentos al buscar.

3. **Mayúsculas.** Escribe `SENS`. Las mismas 5455: FTS5 no distingue mayúsculas.

4. **Apaga la API.** Detén la terminal 1 con Ctrl + C y escribe otra letra en la app: verás «No se pudo buscar.».
   Arráncala otra vez con `npm start` y escribe de nuevo: vuelven los resultados.

## Enlaces

- FTS5 (cadenas, prefijos, `AND` implícito y `bm25`): https://www.sqlite.org/fts5.html
- `useEffect` y la bandera `ignore`: https://react.dev/reference/react/useEffect
- Campo controlado: https://react.dev/reference/react-dom/components/input
- `URL.searchParams`: https://developer.mozilla.org/en-US/docs/Web/API/URL/searchParams
- `URLSearchParams.set`: https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams/set
- `fetch`: https://developer.mozilla.org/en-US/docs/Web/API/Window/fetch
- Peticiones simples de CORS: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS
- `\p{…}` en expresiones regulares: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Unicode_character_class_escape
- Express 5, `req.query`: https://expressjs.com/en/5x/api/request
- Express 5, `res.json`: https://expressjs.com/en/5x/api/response
- Variables de entorno de Vite: https://vite.dev/guide/env-and-mode
- `node:sqlite`: https://nodejs.org/docs/latest-v26.x/api/sqlite.html

Datos verificados el 1 de diciembre de 2026 en sqlite.org, react.dev, developer.mozilla.org, expressjs.com y
nodejs.org.
