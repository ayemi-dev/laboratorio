# Receta: tu primera API en 5 minutos

Video del Laboratorio Ayemi contado como **programa de cocina**: una tabla de picar, una olla, el fuego en el puerto
3000 y, al final, una respuesta JSON real servida en un plato. Aquí está la receta completa para que la cocines tú.

Es **un solo archivo**, [`servidor.js`](servidor.js), y **no instala nada**: solo necesitas Node.js.

## Qué es una API, en una línea

Una forma de que un programa le pida datos a otro. MDN: «An API (Application Programming Interface) is a set of
features and rules that exist inside a software program». Aquí, tu navegador le pide un platillo a tu servidor y el
servidor se lo da en JSON.

## Los ingredientes

Es una **comparación** para entenderlo, no una definición oficial. Lo oficial va entre comillas.

| En el video | La línea real | Lo que dice la documentación |
|---|---|---|
| 1 Node.js (la estufa) | `node servidor.js` | Node.js «is an open-source and cross-platform JavaScript runtime environment» y corre fuera del navegador: «The runtime is intended for use outside of a browser context» (MDN) |
| 1 cucharada de `http` | `const http = require("node:http");` | El módulo `http` viene con Node: no se instala |
| 1 ruta GET, picada | `if (pedido.method === "GET" && pedido.url === "/receta") {` | `message.method`: «The request method as a string» · `message.url`: «Request URL string» · GET «requests a representation of the specified resource» (MDN) |
| 1 JSON en cubitos | `respuesta.end(JSON.stringify(platillo, null, 2));` | `JSON.stringify()` «converts a JavaScript value to a JSON string» (MDN) · `end` «signals to the server that all of the response headers and body have been sent» |
| Todo a la olla | `const servidor = http.createServer((pedido, respuesta) => {` | `createServer` «Returns a new instance of `http.Server`»; tu función se ejecuta con cada pedido |
| Fuego: puerto 3000 | `servidor.listen(3000, () => {` | `listen` «Starts the HTTP server listening for connections» |

Dos detalles del archivo:

- `respuesta.writeHead(200, { "Content-Type": "application/json; charset=utf-8" })` «Sends a response header to the
  request»: 200 significa que el pedido salió bien (MDN: «indicates that a request has succeeded») y el tipo le dice al
  navegador que lo que llega es JSON. El `charset=utf-8` hace que «módulo» se vea con su acento.
- Si pides otra ruta, el servidor responde **404** (MDN: «indicates that the server cannot find the requested
  resource») con `{"error":"Esa receta no existe"}`.

## Pruébalo

En [`comandos.md`](comandos.md) están los pasos: crear la carpeta, pegar el archivo, prender el servidor y pedirle el
platillo desde tu navegador o con `curl`.

## El siguiente paso: Express

Express hace lo mismo con menos líneas y es lo que más vas a ver en proyectos reales. Su ejemplo oficial también usa el
puerto 3000: «This app starts a server and listens on port 3000 for connections.» Ese ya necesita `npm install
express`; esta receta no, para que el primer platillo salga sin nada más.

## Archivos

| Archivo | Para qué |
|---|---|
| [`servidor.js`](servidor.js) | La API completa: una ruta GET que responde un JSON |
| [`comandos.md`](comandos.md) | Paso a paso para cocinarla y tres cambios para practicar |

## Fuentes

| Recurso | Enlace |
|---|---|
| Node.js · Introducción | https://nodejs.org/en/learn/getting-started/introduction-to-nodejs |
| Node.js · Módulo `http` (v26.15.1) | https://nodejs.org/api/http.html |
| Node.js · Descargas (LTS) | https://nodejs.org/en/download |
| MDN · Introducción a Express y Node | https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/Express_Nodejs/Introduction |
| MDN · API | https://developer.mozilla.org/en-US/docs/Glossary/API |
| MDN · GET | https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods/GET |
| MDN · 200 OK | https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/200 |
| MDN · 404 Not Found | https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/404 |
| MDN · `JSON.stringify()` | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/stringify |
| Express · Hello world | https://expressjs.com/en/starter/hello-world.html |

Datos verificados el 22 de diciembre de 2026 en la documentación oficial de Node.js, en MDN Web Docs y en
expressjs.com. Ayemi no tiene relación con la OpenJS Foundation, Mozilla ni Google.

---
Guía: CC BY-SA 4.0 · ¿Quieres tu API o tu sistema a la medida? Lo construimos: https://ayemi.org/enlaces
