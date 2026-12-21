# Comandos · ¿Qué es una API? Explicado con un restaurante

Funciona igual en **Git Bash** (Windows) y en la **Terminal** de Mac y Linux. Cada comando va en su propia línea:
cópialo y pégalo tal cual. Ninguno cambia nada en tu computadora: solo piden y muestran.

## 0. Sin terminal: en tu navegador

Pega esta dirección en la barra de tu navegador y da Enter:

```text
https://www.themealdb.com/api/json/v1/1/filter.php?a=Mexican
```

Lo que ves es la respuesta de la API: texto en **JSON**. Tu navegador acaba de hacer una petición **GET**.

## 1. La misma petición con curl

```bash
curl "https://www.themealdb.com/api/json/v1/1/filter.php?a=Mexican"
```

Las comillas importan: sin ellas, el `?` de la dirección puede confundir a la terminal.

Cómo leer la respuesta:

- Empieza con `{"meals":[` : un **objeto** con una lista llamada `meals` (platillos).
- Cada platillo va entre `{` y `}`, separado por comas, con pares `"nombre":"valor"`:
  `strMeal` (el nombre), `strMealThumb` (la dirección de su foto), `idMeal` (su número), `strArea` (la región) y
  `strCountry` (el país).
- Si ves `\/` en las direcciones, es normal: en JSON la barra se puede escribir así.

## 2. ¿Dónde está el 200?

```bash
curl -i "https://www.themealdb.com/api/json/v1/1/filter.php?a=Mexican"
```

`-i` agrega arriba los **encabezados** de la respuesta. El primer renglón empieza con `HTTP` y trae el **200**: la
cocina dice que tu pedido salió bien. Busca también `Content-Type`, que dice `application/json`, y `Date`, la fecha y
hora (en hora de Greenwich) en que te respondieron.

## 3. Pide un solo platillo por su número

Toma un `idMeal` de la respuesta anterior y pídelo con `lookup.php?i=`. Por ejemplo, el 52826 (lo traía la respuesta
del 21 de diciembre de 2026):

```bash
curl "https://www.themealdb.com/api/json/v1/1/lookup.php?i=52826"
```

Ahora el JSON trae mucho más: ingredientes, medidas e instrucciones. Es otro «platillo» del menú (la documentación).

## Practica en cinco minutos

1. En el comando 1, cambia `Mexican` por `Canadian` (el ejemplo que trae la documentación) y compara la lista.
2. Cuenta cuántos `strMeal` trae tu respuesta: ese es el número de platillos.
3. Con el comando 3, pide el detalle de otro `idMeal` de tu lista y busca su `strInstructions`.

## Avisos

- La clave `1` de la dirección es la **clave de prueba** de TheMealDB: «You can use the test API key "1" during
  development of your app or for educational use». Para publicar una app en una tienda, su documentación pide apoyarlos.
- La base de datos puede cambiar: tu respuesta puede traer otros platillos u otro número.
- En Windows usa **Git Bash** para copiar los comandos tal cual.

---
Datos verificados el 21 de diciembre de 2026 en MDN Web Docs (glosario de API y JSON, GET, 200 OK) y en la documentación
de TheMealDB. Ayemi no tiene relación con Mozilla ni con TheMealDB. Guía: CC BY-SA 4.0.
