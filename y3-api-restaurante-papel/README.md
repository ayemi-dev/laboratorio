# ¿Qué es una API? Explicado con un restaurante

Video de la serie **Desarrollo web: stacks y frameworks** del Laboratorio Ayemi, contado en stop motion de papel. Si
después quieres hacer **tu propia** API, sigue con [tu primera API con Node y SQLite](../h7-api-node-sqlite/).

## La idea: un restaurante

Es una **comparación** para entenderlo, no una definición oficial:

| En el restaurante | En el software | Qué hace |
|---|---|---|
| Tú, el cliente | La **app** (el cliente) | Pide lo que necesita |
| El mesero | La **API** | Lleva tu pedido y te trae la respuesta |
| La cocina | El **servidor** | Prepara la respuesta; tú nunca entras |
| El menú | La **documentación** | Dice qué puedes pedir y cómo |

Lo que dice MDN:

- **API:** «An API (Application Programming Interface) is a set of features and rules that exist inside a software
  program» (MDN · Glossary: API). Es la forma en que **otro programa** habla con ese programa.
- **Servidor y cliente:** «A server is a software or hardware offering a service to a user, usually referred to as
  client.» (MDN · Glossary: Server)

## La petición real del video

```text
GET https://www.themealdb.com/api/json/v1/1/filter.php?a=Mexican
```

- **GET** pide algo sin mandar nada que guardar: «The GET HTTP method requests a representation of the specified
  resource.» (MDN · GET)
- **TheMealDB** es una API gratuita de recetas. Su clave de prueba `1` (el `1` que ves en la dirección) es para
  aprender: «You can use the test API key "1" during development of your app or for educational use».
- **`filter.php?a=Mexican`** es un platillo de su menú: filtrar recetas por región (`a` de *area*).
- La respuesta llega con **200 OK** («indicates that a request has succeeded», MDN) y en **JSON**, un formato de texto
  para intercambiar datos («"JavaScript Object Notation" (JSON) is a data-interchange format.», MDN).

El 21 de diciembre de 2026 respondió **seis platillos**. Cada uno trae su nombre (`strMeal`), una foto (`strMealThumb`),
su número (`idMeal`), la región (`strArea`) y el país (`strCountry`). La base de datos puede crecer, así que tú puedes
ver otro número.

## Pruébalo

En [`comandos.md`](comandos.md) está la petición en el navegador y con `curl`, cómo ver el 200 y cómo pedir el detalle
de un solo platillo con su número. En Windows 10 y 11, `curl` ya viene instalado; usa **Git Bash** para copiar los
comandos tal cual.

## Archivos

| Archivo | Para qué |
|---|---|
| [`comandos.md`](comandos.md) | Cada petición, cómo leer la respuesta y una práctica de cinco minutos |

## Fuentes

| Recurso | Enlace |
|---|---|
| MDN · Glossary: API | https://developer.mozilla.org/en-US/docs/Glossary/API |
| MDN · GET | https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods/GET |
| MDN · Glossary: JSON | https://developer.mozilla.org/en-US/docs/Glossary/JSON |
| MDN · 200 OK | https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/200 |
| MDN · Glossary: Server | https://developer.mozilla.org/en-US/docs/Glossary/Server |
| TheMealDB · documentación de la API | https://www.themealdb.com/api.php |
| Siguiente paso: tu propia API | [`../h7-api-node-sqlite/`](../h7-api-node-sqlite/) |

Datos verificados el 21 de diciembre de 2026 en MDN Web Docs y en la documentación de TheMealDB. Ayemi no tiene relación
con Mozilla ni con TheMealDB.

---
Guía: CC BY-SA 4.0 · ¿Necesitas conectar tu sistema con otro? Lo construimos: https://ayemi.org/enlaces
