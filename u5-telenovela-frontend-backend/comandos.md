# Cómo funciona, renglón por renglón

Abre `servidores.py` y `frontend.html` con cualquier editor de texto. Los números de renglón son los de cada archivo.

## 1. El error, en un solo renglón (`servidores.py`, renglones 16 y 17)

```python
# El error: Backend autoriza un origen que no es el de Frontend (otro puerto).
PERMITIDO = 'http://localhost:8000' if ARREGLADO else 'http://localhost:3000'
```

Sin `--arreglado`, Backend autoriza a `http://localhost:3000`, un origen que no es el de Frontend. Es un error común:
el proyecto cambió de puerto y la configuración de CORS se quedó con el viejo.

## 2. Backend responde 200 de todos modos (`servidores.py`, renglones 40 a 48)

```python
        codigo = 200
        cuerpo = '{"mensaje": "Aquí están tus datos"}'.encode('utf-8')
        self.send_response(codigo)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Access-Control-Allow-Origin', PERMITIDO)
        self.end_headers()
        self.wfile.write(cuerpo)
        origen = self.headers.get('Origin')
        print(f'Backend: GET /datos pedido desde {origen}. Respondí {codigo}.', flush=True)
```

Backend no revisa nada: responde con su código, sus datos y la cabecera `Access-Control-Allow-Origin`. Quien decide si
el JavaScript puede leer la respuesta es **el navegador**, comparando esa cabecera con el origen de la página
(`Origin`, que el navegador agrega solo).

## 3. Frontend pide y muestra (`frontend.html`, renglones 22 a 35)

```js
fetch('http://localhost:8001/datos')
  .then((respuesta) => {
    estado.textContent = respuesta.status + ' ' + respuesta.statusText;
    estado.className = respuesta.ok ? 'bien' : 'mal';
    return respuesta.json();
  })
  .then((datos) => {
    detalle.textContent = datos.mensaje;
  })
  .catch((error) => {
    estado.textContent = 'Error: ' + error.message;
    estado.className = 'mal';
    detalle.textContent = 'No veo el estado. Mira la consola (F12).';
  });
```

Si el navegador entrega la respuesta, se ve su código (`200 OK`). Si la bloquea por CORS, `fetch` se rechaza y cae en
`catch` con un `TypeError` cuyo mensaje en Chrome es `Failed to fetch`: el JavaScript no puede saber el código ni el
motivo. Por eso el detalle está en la consola.

## Retos de cinco minutos

Detén los servidores con Ctrl+C, haz el cambio en `servidores.py`, guarda, vuelve a correr el comando del reto y
recarga http://localhost:8000. Probamos los tres en Chrome.

1. **Abre la puerta a todos.** En el renglón 17, cambia todo el renglón por:

   ```python
   PERMITIDO = '*'
   ```

   y corre `python servidores.py`. La página dice `200 OK`: `*` autoriza a cualquier origen. Sirve para datos públicos;
   para una API con sesión o datos privados, autoriza solo tu origen.

2. **Un 500 de verdad.** Deja el renglón 17 como estaba y en el renglón 40 cambia `200` por `500`:

   ```python
           codigo = 500
   ```

   y corre `python servidores.py --arreglado`. La página dice `500 Internal Server Error` y **no** `Failed to fetch`:
   con CORS bien configurado, `fetch` te entrega la respuesta aunque sea un error, y tú la ves. Regresa el `200` al
   terminar.

3. **Sin cabecera.** Borra el renglón 44 (el de `Access-Control-Allow-Origin`) y corre
   `python servidores.py --arreglado`. Vuelve `Failed to fetch`, y la consola ahora dice
   `No 'Access-Control-Allow-Origin' header is present on the requested resource.`

¿Te ha traicionado CORS? Cuéntanos en los comentarios del video.
