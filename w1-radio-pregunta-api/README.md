# ¿Qué es una API? La pregunta de la cabina

Saga H · Desarrollo web: stacks y frameworks, del Laboratorio Ayemi. En el video, una oyente llama a una cabina de
radio nocturna y pregunta «¿Qué es una API?». El locutor responde con un restaurante: tú pides desde la mesa, el mesero
lleva tu pedido a la cocina y te regresa el platillo; tú nunca entras a la cocina. Aquí está esa cocina de verdad: una
API mínima en Python que atiende pedidos.

## La idea en una línea

Una **API** es la forma acordada en que un programa le pide algo a otro. Tu app (la mesa) pide; la API (el mesero)
lleva el pedido con reglas fijas; el servidor (la cocina) prepara la respuesta; y tu app nunca ve cómo se cocinó.

## La cocina

`cocina.py` usa solo la biblioteca estándar de Python (`http.server` y `json`). Atiende dos pedidos:

| Pedido | Respuesta |
|---|---|
| `GET /menu` | `200 OK` y `{"menu": ["tacos", "enchiladas", "pozole"]}` |
| `GET /pedido?platillo=tacos` | `200 OK` y `{"platillo": "tacos", "estado": "listo"}` |
| `GET /pedido?platillo=pizza` | `404 Not Found` y `{"error": "Ese platillo no está en el menú"}` |

El menú es la documentación de la API: te dice qué puedes pedir y cómo. Si pides algo que no está, la cocina no
improvisa: responde con un error claro.

## Lo que dicen las fuentes oficiales

| Dato | Lo que dice la fuente | Fuente oficial |
|---|---|---|
| Qué es una API | «Una API (interfaz de programación de aplicaciones, por sus siglas en inglés) es un conjunto de funcionalidades y reglas integradas en un programa de software (la aplicación) que permiten interactuar con él mediante software, a diferencia de una interfaz de usuario pensada para personas.» | [MDN, Glosario: API](https://developer.mozilla.org/es/docs/Glossary/API) |
| La API como acuerdo | «Una API puede verse como un contrato sencillo (la interfaz) entre la aplicación que la ofrece y otros elementos, como software o hardware de terceros.» | misma página |
| Pedir con `GET` | «The GET HTTP method requests a representation of the specified resource.» | [MDN, GET](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods/GET) |
| Qué significa `200 OK` | «The HTTP 200 OK successful response status code indicates that a request has succeeded.» | [MDN, 200 OK](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/200) |
| Qué es JSON | «JavaScript Object Notation (JSON) is a data-interchange format.» | [MDN, Glosario: JSON](https://developer.mozilla.org/en-US/docs/Glossary/JSON) |
| `http.server` | «This module defines classes for implementing HTTP servers.» | [Documentación de Python, `http.server`](https://docs.python.org/3/library/http.server.html) |

Revisado el 26 de diciembre de 2026 (glosario de MDN en español modificado el 4 de noviembre de 2026; documentación de
Python 3.15.3).

## Letra chica

- El restaurante es una **comparación** para entender la idea, no una definición oficial.
- La cabina de radio, la oyente y el locutor del video son ficción; la animación está hecha con código y las voces se
  generaron con IA.
- `http.server` sirve para aprender, no para producción: su propia documentación dice «`http.server` is not
  recommended for production». Por eso la cocina solo escucha en tu computadora (`127.0.0.1`) y no guarda nada.

## Córrelo tú

Los pasos están en [`comandos.md`](comandos.md). Solo necesitas Python 3 y una terminal con `curl` (Git Bash en
Windows, o la Terminal de Mac y Linux).

La serie de desarrollo web sigue en nuestro canal.
