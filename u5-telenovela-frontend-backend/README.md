# Origen cruzado: Backend respondió 200 y Frontend vio un error

Video de la serie **Web desde cero** del Laboratorio Ayemi, en formato de telenovela: Frontend le pide datos a Backend,
recibe «Failed to fetch» y cree que Backend le falló con un 500. El giro: **Backend sí respondió 200**. Lo que pasó es
que **CORS estaba mal configurado** y el navegador no dejó que el JavaScript de Frontend leyera la respuesta.

La telenovela es una animación; **el error es real**, y lo puedes reproducir tú en dos minutos con
[`servidores.py`](servidores.py) y [`frontend.html`](frontend.html).

## Pruébalo

Necesitas Python 3 (sin librerías) y un navegador. Descarga los dos archivos en la misma carpeta, abre una terminal
ahí y corre:

```text
python servidores.py
```

En macOS o Linux puede llamarse `python3`. Abre http://localhost:8000 en tu navegador. Vas a ver:

```text
Error: Failed to fetch
No veo el estado. Mira la consola (F12).
```

Pero en la terminal, Backend dice que respondió bien:

```text
Backend: GET /datos pedido desde http://localhost:8000. Respondí 200.
```

Y en la consola del navegador (F12) está la verdad:

```text
Access to fetch at 'http://localhost:8001/datos' from origin 'http://localhost:8000' has been blocked by CORS policy:
The 'Access-Control-Allow-Origin' header has a value 'http://localhost:3000' that is not equal to the supplied origin.
```

Detén los servidores con Ctrl+C y córrelos arreglados:

```text
python servidores.py --arreglado
```

Recarga la página: ahora dice `200 OK` y `Aquí están tus datos`. Probado en Google Chrome 159 y Python 3 el 24 de
diciembre de 2026.

## Qué pasó

| Paso | Qué pasa |
|---|---|
| 1 | Frontend vive en `http://localhost:8000` y le pide datos a Backend, que vive en `http://localhost:8001`. Mismo host, **otro puerto**: para el navegador son **orígenes distintos** (el origen es protocolo, host y puerto). |
| 2 | Backend recibe la petición y responde **200** con sus datos y la cabecera `Access-Control-Allow-Origin: http://localhost:3000`. |
| 3 | El navegador compara: la cabecera autoriza a `localhost:3000`, pero quien pidió es `localhost:8000`. **No coincide**, así que no le entrega la respuesta al JavaScript. |
| 4 | `fetch` se rechaza con un `TypeError` («Failed to fetch»). El JavaScript **no puede ver** el código de estado ni el motivo: el detalle solo está en la consola del navegador. |
| 5 | El arreglo: que Backend autorice el origen correcto, `http://localhost:8000` (renglón 17 de `servidores.py`). |

**Ojo:** un 500 de verdad **no** da «Failed to fetch». Si el servidor responde con un error HTTP y CORS está bien,
`fetch` te entrega la respuesta y tú revisas `respuesta.ok` y `respuesta.status` (lo pruebas en el reto 2).

CORS no es un error de Backend ni una protección del servidor: es una regla que **aplica el navegador** a las
peticiones que hace tu JavaScript a otro origen. Por eso Backend «no se entera» de nada.

Cómo está hecho, renglón por renglón, y tres retos: [`comandos.md`](comandos.md).

## Archivos

| Archivo | Para qué |
|---|---|
| [`servidores.py`](servidores.py) | Levanta Frontend (puerto 8000) y Backend (puerto 8001) con Python, sin librerías (69 líneas) |
| [`frontend.html`](frontend.html) | La página de Frontend: pide `/datos` con `fetch` y muestra el estado o el error (38 líneas) |
| [`comandos.md`](comandos.md) | Cómo funciona y tres retos de cinco minutos |

## Documentación

| Recurso | Enlace |
|---|---|
| CORS (guía) | https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS |
| `Access-Control-Allow-Origin` | https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Origin |
| Errores de CORS | https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS/Errors |
| Política del mismo origen | https://developer.mozilla.org/en-US/docs/Web/Security/Same-origin_policy |
| `fetch()` | https://developer.mozilla.org/en-US/docs/Web/API/Window/fetch |
| 200 OK | https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/200 |
| 500 Internal Server Error | https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/500 |

Verificado el 24 de diciembre de 2026 en MDN Web Docs y probado en Google Chrome. Ayemi no tiene relación con Mozilla.
La serie Web desde cero sigue en nuestro canal.

---
Guía: CC BY-SA 4.0 · ¿Necesitas algo más específico? Lo construimos: https://ayemi.org/enlaces
