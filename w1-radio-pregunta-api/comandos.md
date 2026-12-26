# Comandos · Pídele tacos a una API

`cocina.py` es una API mínima: recibe pedidos y responde en JSON. Solo escucha en tu computadora y no guarda nada.

Funciona igual en **Git Bash** (Windows) y en la **Terminal** de Mac y Linux, si tienes Python 3. Cada comando va en su
propia línea: cópialo y pégalo tal cual. En algunas computadoras con Windows el comando se llama `py` en vez de
`python`; en Mac y Linux puede llamarse `python3`. (En PowerShell, `curl` es otro comando: usa Git Bash.)

## 1. Descarga la cocina

Descarga [`cocina.py`](cocina.py) desde esta carpeta del repositorio y entra en la carpeta donde lo guardaste (por
ejemplo, Descargas):

```bash
cd ~/Downloads
```

Si tu carpeta se llama distinto, cambia `Downloads` por su nombre.

## 2. Abre la cocina

```bash
python cocina.py
```

Debe mostrar:

```text
La cocina está abierta en http://localhost:8000 (Ctrl+C para cerrar)
```

Deja esa terminal abierta: es la cocina.

## 3. Pide como lo haría una app

Abre **otra** terminal y pide tacos:

```bash
curl -i "http://localhost:8000/pedido?platillo=tacos"
```

La respuesta empieza con el código y termina con el platillo en JSON:

```text
HTTP/1.0 200 OK
Server: BaseHTTP/0.6 Python/3.12.10
Date: Sat, 26 Dec 2026 13:15:10 GMT
Content-Type: application/json; charset=utf-8
Content-Length: 40

{"platillo": "tacos", "estado": "listo"}
```

(La versión de Python y la fecha cambian en cada computadora.) En la terminal de la cocina aparece:

```text
Cocina: llegó un pedido de tacos.
```

## 4. Lee el menú

```bash
curl "http://localhost:8000/menu"
```

```text
{"menu": ["tacos", "enchiladas", "pozole"]}
```

## 5. Pide algo que no está en el menú

```bash
curl -i "http://localhost:8000/pedido?platillo=pizza"
```

La cocina no improvisa: responde `HTTP/1.0 404 Not Found` y `{"error": "Ese platillo no está en el menú"}`.

Para cerrar la cocina, vuelve a su terminal y presiona `Ctrl+C`.

## Practica en cinco minutos

1. Agrega `"tamales"` a la lista `MENU` de `cocina.py`, cierra la cocina con `Ctrl+C`, ábrela de nuevo y pide tamales.
2. Abre `http://localhost:8000/menu` en tu navegador: también es una app que le pide algo a la API.
3. Piensa en una app que usas a diario: ¿qué le pide a su «cocina» cuando tocas un botón?

Probado el 26 de diciembre de 2026 con Python 3.12.10 y curl 8.8.0 en Git Bash (Windows).
