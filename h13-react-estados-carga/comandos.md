# Carga, error y vacío bien hechos en React · la guía del video

## 1. Lo que necesitas

- **Node.js 26** (https://nodejs.org/). Comprueba la versión:

  ```bash
  node --version
  ```

- Esta carpeta, con `api/` (la API de práctica) y `web/` (la app de React con Vite).

**En Windows, usa Git Bash:** los comandos de esta guía se copian tal cual.

## 2. Córrela en dos terminales

**Terminal 1, la API** (desde `api`):

```bash
npm install
npm start
```

Verás `API en el puerto 3000 (5 tareas)`. La API responde en `GET /tareas` con cinco tareas falsas, **después de
esperar un segundo y medio a propósito** (`RETRASO` en `servidor.js`): sin esa espera, en tu computadora respondería
casi al instante y no alcanzarías a ver la carga.

**Terminal 2, la app** (desde `web`). Primero crea `.env` a partir del ejemplo; su único renglón es la dirección de
tu API (`VITE_API_URL=http://localhost:3000`):

```bash
cp .env.ejemplo .env
npm install
npm run dev
```

Abre `http://localhost:5173/`. Verás «Mis tareas» y tres filas grises que pulsan; un segundo y medio después, las
cinco tareas:

```text
Revisar la bomba del sótano
Calibrar el sensor del patio
Cambiar el cable del taller
Probar la antena de la azotea
Limpiar el ventilador del garaje
```

## 3. Las cuatro caras

Una lista que pide sus datos pasa por estas caras. En `App.jsx` se eligen con `if` y `else if`, **en este orden**:

```text
carga  →  error  →  vacía  →  datos
```

1. **Carga** (`carga` es `true`): el componente `Esqueleto`. Va primero porque, mientras llega la respuesta, todavía
   no sabes si habrá error, lista vacía o datos.
2. **Error** (`error` es `true`): el componente `Fallo`, con «No se pudieron cargar.» y el botón **Reintentar**.
3. **Vacía** (`tareas.length === 0`): «Aún no hay tareas.». La API respondió bien, solo que sin tareas: **no es un
   error** y no debe verse como uno.
4. **Datos**: el componente `Lista`, la de H5.

## 4. Cada parte del código

**La API (`api/servidor.js`)**

| Parte | Qué hace |
|---|---|
| `textos` y `tareas` | Cinco tareas falsas de práctica; cada una con su `id` y su `texto` |
| `process.argv.includes('--vacia')` | Con `npm run vacia`, la API arranca con cero tareas: así pruebas la cara vacía sin tocar el código |
| `RETRASO = 1500` y `setTimeout` | Espera un segundo y medio antes de responder, a propósito, para que la carga se vea |
| `res.set('Access-Control-Allow-Origin', ORIGEN)` | El CORS de H8 y H11: deja pasar a tu app de React desde `http://localhost:5173`. Este `GET` no lleva encabezados propios, así que no hace falta más |
| `res.json(tareas)` | Responde la lista como JSON |

**La app (`web/src/`)**

| Parte | Qué hace |
|---|---|
| `api.js` → `pedirTareas()` | El de H5: pide `GET /tareas` con `fetch` y, si la API responde con error (`res.ok` es falso), lanza uno. `fetch` solo falla por su cuenta si no hay red o la API está apagada |
| `useState` para `tareas`, `carga`, `error` e `intento` | Los tres estados de H5 y uno nuevo, `intento`, que cuenta los reintentos |
| `useEffect(…, [intento])` | El efecto de H5. Ahora depende de `intento`: cada vez que cambia, React corre la limpieza del efecto anterior y vuelve a correr el efecto, que pide otra vez |
| `let ignorar = false;` y `ignorar = true;` | La bandera de H5: si una respuesta vieja llega tarde (por ejemplo, después de pulsar Reintentar), ya no cambia la lista |
| `reintentar()` | Quita el error, vuelve a la carga y sube `intento` en uno |
| `let cara;` y los `if` | Eligen la cara en el orden de la sección 3 |
| `tareas.length === 0` | La comparación va completa. Si escribieras `tareas.length && …`, con cero tareas React mostraría un `0` en la página |
| `Caras.jsx` → `Esqueleto` | Tres `<li className="hueso" />`: filas sin texto, con la misma altura que una tarea. Lleva `aria-hidden="true"`: un lector de pantalla no lee filas vacías |
| `Caras.jsx` → `Fallo` | El mensaje de error y el botón. Lleva `role="alert"`: un lector de pantalla lo anuncia en cuanto aparece |
| `Caras.jsx` → `Lista` | La lista de H5, con `key={t.id}` |
| `<main aria-busy={carga}>` | Mientras carga, `aria-busy="true"` avisa que esa zona se está actualizando; al terminar, `"false"` |
| `index.css` → `.hueso` y `@keyframes pulso` | La animación del esqueleto: la opacidad baja y sube sin parar (`infinite alternate`) |
| `@media (prefers-reduced-motion: reduce)` | Si la persona activó en su equipo la opción de reducir el movimiento, el esqueleto se queda quieto |

## 5. Lo que conviene recordar

- **El orden importa.** Si revisas la lista vacía antes que la carga, al abrir la página verás «Aún no hay tareas.»
  durante la carga: `tareas` empieza como `[]`.
- **Vacía no es error.** Una respuesta 200 con `[]` es un éxito. Si las dos caras dicen lo mismo, la persona no sabe
  si debe reintentar o si de verdad no hay nada.
- **Un error sin salida es un callejón.** Dile qué pasó y dale un botón para intentarlo de nuevo.
- **En desarrollo verás dos peticiones por carga.** Es el modo estricto de React y no es un error; en producción hay
  una sola. No lo quites.
- **El retraso es solo para la práctica.** En tu proyecto, borra `RETRASO` y el `setTimeout`: responde con
  `res.json(tareas)` directo.
- **Si usas un framework**, React recomienda su propio mecanismo para traer datos: es más eficiente que un efecto
  escrito a mano.
- **Si Vite arranca en otro puerto** (lo dice al arrancar), el origen cambia y la API lo bloquea: cierra lo que usa el
  5173 o cambia `ORIGEN` en `servidor.js`.

## 6. Practica en cinco minutos

Con la API y la app corriendo:

1. **Apaga la API.** Detén la terminal 1 con Ctrl + C y recarga la página: el esqueleto apenas parpadea y aparecen
   «No se pudieron cargar.» y **Reintentar**. Arranca otra vez la API:

   ```bash
   npm start
   ```

   y pulsa **Reintentar**: esqueleto y luego las cinco tareas.

2. **La lista vacía.** Detén la API con Ctrl + C y arráncala sin tareas:

   ```bash
   npm run vacia
   ```

   Recarga la página: esqueleto y luego «Aún no hay tareas.», sin botón.

3. **Menos movimiento.** En Windows, en Configuración, Accesibilidad, Efectos visuales, apaga «Efectos de animación»
   (en Mac: Accesibilidad, Pantalla, «Reducir movimiento»). Recarga: el esqueleto aparece quieto. Vuelve a dejarlo como
   estaba.

4. **Rompe el orden.** En `App.jsx`, cambia de lugar el `if (carga)` y el `else if (tareas.length === 0)` (con la API
   en `npm start`) y recarga: durante la carga dice «Aún no hay tareas.». Regrésalos a su lugar.

## Enlaces

- Renderizado condicional y el aviso de `&&` con números: https://react.dev/learn/conditional-rendering
- `useEffect`, la bandera `ignore` y las dependencias: https://react.dev/reference/react/useEffect
- Dos peticiones en desarrollo: https://react.dev/learn/synchronizing-with-effects
- `fetch`: https://developer.mozilla.org/en-US/docs/Web/API/Window/fetch
- `Response.ok`: https://developer.mozilla.org/en-US/docs/Web/API/Response/ok
- `aria-busy`: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-busy
- Rol `alert`: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/alert_role
- `prefers-reduced-motion`: https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion
- Variables de entorno de Vite: https://vite.dev/guide/env-and-mode
- Express 5, `res.json`: https://expressjs.com/en/5x/api/response

Datos verificados el 1 de diciembre de 2026 en react.dev y developer.mozilla.org.
