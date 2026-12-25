# Comandos · Tour por ayemi.org

Necesitas **Google Chrome** instalado. Cada comando va en su propia línea: cópialo y pégalo tal cual. Las fotos quedan
en la carpeta donde estás.

## 1. Abre cada sección en tu navegador

Pega cada dirección en la barra del navegador:

```text
https://ayemi.org/#inicio
https://ayemi.org/#que-construimos
https://ayemi.org/#como-trabajamos
https://ayemi.org/#sin-cajas-negras
https://ayemi.org/#es-tuyo
```

## 2. Fotografía la portada con Chrome sin interfaz

La foto sale de 1080 × 1920 (vista de teléfono de 540 × 960 a doble densidad), lista para una historia o un reel.

**PowerShell** (Windows):

```powershell
& "C:\Program Files\Google\Chrome\Application\chrome.exe" --headless=new --hide-scrollbars --window-size=540,960 --force-device-scale-factor=2 --virtual-time-budget=6000 --screenshot="$PWD\inicio.png" "https://ayemi.org/?captura=inicio&formato=9x16"
```

**Git Bash** (Windows):

```bash
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --hide-scrollbars --window-size=540,960 --force-device-scale-factor=2 --virtual-time-budget=6000 --screenshot="$(pwd -W)/inicio.png" "https://ayemi.org/?captura=inicio&formato=9x16"
```

**Terminal** (Mac):

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --window-size=540,960 --force-device-scale-factor=2 --virtual-time-budget=6000 --screenshot="$PWD/inicio.png" "https://ayemi.org/?captura=inicio&formato=9x16"
```

Debe aparecer `inicio.png` en tu carpeta.

## 3. Otra sección

Cambia las dos veces que aparece `inicio` por la sección que quieras. Por ejemplo, en PowerShell:

```powershell
& "C:\Program Files\Google\Chrome\Application\chrome.exe" --headless=new --hide-scrollbars --window-size=540,960 --force-device-scale-factor=2 --virtual-time-budget=6000 --screenshot="$PWD\que-construimos.png" "https://ayemi.org/?captura=que-construimos&formato=9x16"
```

`--virtual-time-budget=6000` le da a la página seis segundos para cargar letras e imágenes antes de la foto. Las
secciones con animación continua (`como-trabajamos`, `sin-cajas-negras` y `es-tuyo`) pueden no terminar con ese
tiempo virtual: si el comando tarda más de un minuto, deténlo con `Ctrl+C` y ábrelas en el navegador (paso 1).
