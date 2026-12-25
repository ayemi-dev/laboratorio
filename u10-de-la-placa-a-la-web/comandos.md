# Del QR a la página · comandos

Guía del video. El porqué de cada paso está en [`README.md`](README.md). Funcionan igual en la terminal de Windows
(PowerShell), macOS y Linux. Necesitas Python 3.10 o más nuevo y `curl` (Windows 10 y 11 ya lo traen; en PowerShell
escribe `curl.exe` en vez de `curl`).

## 1. Ver la redirección

Pide solo las cabeceras de la dirección del QR:

```text
curl -I https://ayemi.org/p/esp32
```

En la primera línea verás el código (`302` o `307`) y, entre las cabeceras, la que empieza con `location`, con el
destino: `/pcb#esp32`. Esa es la redirección temporal.

Para que `curl` la siga y te diga a dónde llegó:

```text
curl -s -L -o salida.html -w "%{url_effective}" https://ayemi.org/p/esp32
```

(El ancla `#esp32` no viaja al servidor: la aplica el navegador al llegar.)

## 2. Leer el QR del render de la placa

Instala OpenCV para Python:

```text
python -m pip install opencv-python
```

Baja el render de la cara inferior que muestra la página:

```text
curl -o inferior.webp https://ayemi.org/pcb/esp32/inferior.webp
```

Léelo:

```text
python -c "import cv2; print(cv2.QRCodeDetector().detectAndDecode(cv2.imread('inferior.webp'))[0])"
```

Debe imprimir `https://ayemi.org/p/esp32`.

## 3. Hacer tu QR

Instala segno:

```text
python -m pip install segno
```

Genera el mismo QR que lleva la placa y mira su versión y su nivel:

```text
python -c "import segno; qr = segno.make('https://ayemi.org/p/esp32', error='m', micro=False); print(qr.designator); qr.save('qr.png', scale=10)"
```

Imprime `2-M` (versión 2, corrección M) y guarda `qr.png`. Compruébalo con el lector del paso 2:

```text
python -c "import cv2; print(cv2.QRCodeDetector().detectAndDecode(cv2.imread('qr.png'))[0])"
```

Para el tuyo, cambia `https://ayemi.org/p/esp32` por **tu dirección corta**. Para la serigrafía de una placa, guárdalo
en SVG, que no pierde nitidez a ningún tamaño:

```text
python -c "import segno; segno.make('https://ayemi.org/p/esp32', error='m', micro=False).save('qr.svg')"
```

## Revisa antes de fabricar

| Pregunta | Si la respuesta es «no» |
|---|---|
| ¿El QR lleva una dirección corta tuya y no la dirección larga de la página? | Crea la dirección corta y una redirección temporal |
| ¿`curl -I` muestra 302 o 307 y la cabecera `location` correcta? | Revisa la regla del servidor |
| ¿El paso 2 lee el QR en el render de tu placa? | Agranda el QR o deja más margen claro alrededor |
| ¿Se lee con el celular en una impresión a escala 1:1? | Agranda el QR o sube el nivel de corrección |
