# Comandos · Scroll por ayemi.org

Necesitas **Google Chrome** instalado. Cada comando va en su propia línea: cópialo y pégalo tal cual. Las fotos quedan
en la carpeta donde estás.

## 1. Abre cada página en tu navegador

Pega cada dirección en la barra del navegador:

```text
https://ayemi.org/
https://ayemi.org/proyectos
https://ayemi.org/laboratorio
https://ayemi.org/enlaces
```

## 2. Fotografía una página en vista de teléfono

La foto sale de 1080 × 1920 (vista de teléfono de 540 × 960 a doble densidad), lista para una historia o un reel.

**PowerShell** (Windows):

```powershell
& "C:\Program Files\Google\Chrome\Application\chrome.exe" --headless=new --hide-scrollbars --window-size=540,960 --force-device-scale-factor=2 --virtual-time-budget=6000 --screenshot="$PWD\proyectos.png" "https://ayemi.org/proyectos"
```

**Git Bash** (Windows):

```bash
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --hide-scrollbars --window-size=540,960 --force-device-scale-factor=2 --virtual-time-budget=6000 --screenshot="$(pwd -W)/proyectos.png" "https://ayemi.org/proyectos"
```

**Terminal** (Mac):

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --window-size=540,960 --force-device-scale-factor=2 --virtual-time-budget=6000 --screenshot="$PWD/proyectos.png" "https://ayemi.org/proyectos"
```

Debe aparecer `proyectos.png` en tu carpeta.

## 3. Otra página

Cambia las dos veces que aparece `proyectos` por `laboratorio` o `enlaces`. Por ejemplo, en PowerShell:

```powershell
& "C:\Program Files\Google\Chrome\Application\chrome.exe" --headless=new --hide-scrollbars --window-size=540,960 --force-device-scale-factor=2 --virtual-time-budget=6000 --screenshot="$PWD\laboratorio.png" "https://ayemi.org/laboratorio"
```

Para la portada, la foto se llama `portada.png` y la dirección es `https://ayemi.org/`:

```powershell
& "C:\Program Files\Google\Chrome\Application\chrome.exe" --headless=new --hide-scrollbars --window-size=540,960 --force-device-scale-factor=2 --virtual-time-budget=6000 --screenshot="$PWD\portada.png" "https://ayemi.org/"
```

`--virtual-time-budget=6000` le da a la página seis segundos para cargar letras e imágenes antes de la foto. La portada
tiene animación continua (el circuito y la aurora) y puede no terminar con ese tiempo virtual: si el comando tarda más de
un minuto, deténlo con `Ctrl+C` y ábrela en el navegador (paso 1).
