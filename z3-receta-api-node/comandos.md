# Comandos · Receta: tu primera API en 5 minutos

Funciona igual en **Git Bash** (Windows) y en la **Terminal** de Mac y Linux. Cada comando va en su propia línea:
cópialo y pégalo tal cual.

## 0. Revisa que tengas la estufa (Node.js)

```bash
node --version
```

Si sale un número como `v26.15.1`, ya está. Si dice que no encuentra `node`, instala la versión **LTS** desde
https://nodejs.org/en/download y abre otra terminal.

## 1. Saca la tabla (crea la carpeta y el archivo)

```bash
mkdir mi-api
cd mi-api
touch servidor.js
```

`mkdir` crea la carpeta, `cd` entra en ella y `touch` crea el archivo vacío.

## 2. Pon los ingredientes

Abre `servidor.js` con tu editor (VS Code, el Bloc de notas o el que tengas), pega dentro el contenido de
[`servidor.js`](servidor.js) de esta carpeta y guarda.

## 3. Prende el fuego

```bash
node servidor.js
```

Debe salir:

```text
Cocinando en http://localhost:3000/receta
```

La terminal se queda «ocupada»: es tu servidor escuchando. No la cierres.

## 4. Sirve el platillo

Abre esta dirección en tu navegador:

```text
http://localhost:3000/receta
```

Verás el JSON con `"platillo": "Tu primera API"`. También puedes pedirlo desde **otra** terminal:

```bash
curl -i http://localhost:3000/receta
```

`-i` muestra también el encabezado: `HTTP/1.1 200 OK` y `Content-Type: application/json; charset=utf-8`.

Prueba una ruta que no existe:

```bash
curl -i http://localhost:3000/otra
```

Responde `404` con `{"error":"Esa receta no existe"}`.

## 5. Apaga la estufa

En la terminal donde corre el servidor, presiona **Ctrl + C**.

## Practica en cinco minutos

Cambia una cosa, guarda, apaga con Ctrl + C, vuelve a correr `node servidor.js` y recarga el navegador:

1. **Otro platillo:** cambia `"Tu primera API"` por el nombre de tu platillo. No borres las comillas.
2. **Un ingrediente más:** agrega `"aguacate"` al final de la lista `ingredientes` (con una coma antes).
3. **Otro puerto:** cambia `3000` por `3001` en `servidor.listen(3000, ...)` y abre `http://localhost:3001/receta`.

## Si algo no sale

- **`EADDRINUSE`:** el puerto 3000 ya está ocupado (quizá dejaste otro servidor prendido). Apágalo con Ctrl + C o usa
  otro puerto, como en el cambio 3.
- **El navegador dice que no puede conectarse:** el servidor no está corriendo; revisa que la terminal siga mostrando
  «Cocinando en…».
- **Sale `{"error":"Esa receta no existe"}`:** la ruta está mal escrita; es `/receta`, sin acento y en minúsculas.
- **Un cambio no aparece:** Node no recarga solo; apaga con Ctrl + C y vuelve a correr `node servidor.js`.
