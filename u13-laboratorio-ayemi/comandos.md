# Comandos · Expedientes del laboratorio

Cada comando va en su propia línea: cópialo y pégalo tal cual. Las fotos y las carpetas quedan donde estás.

## 1. Abre cada expediente en tu navegador

Pega cada dirección en la barra del navegador. La página baja sola hasta el expediente:

```text
https://ayemi.org/laboratorio#atmega328p
https://ayemi.org/laboratorio#esp32
https://ayemi.org/laboratorio#stm32
https://ayemi.org/laboratorio#wabot
```

En cada placa, prueba los botones **Perspectiva**, **Superior** e **Inferior**. En WaBot, el enlace **Leer la
documentación de la API** abre:

```text
https://wabot-panel.vercel.app/docs
```

## 2. Fotografía el Laboratorio con Chrome sin interfaz

Necesitas **Google Chrome** instalado. La foto sale de 1080 × 1920 (vista de teléfono de 540 × 960 a doble densidad)
y muestra el principio de la página.

**PowerShell** (Windows):

```powershell
& "C:\Program Files\Google\Chrome\Application\chrome.exe" --headless=new --hide-scrollbars --window-size=540,960 --force-device-scale-factor=2 --virtual-time-budget=6000 --screenshot="$PWD\laboratorio.png" "https://ayemi.org/laboratorio"
```

**Git Bash** (Windows):

```bash
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --hide-scrollbars --window-size=540,960 --force-device-scale-factor=2 --virtual-time-budget=6000 --screenshot="$(pwd -W)/laboratorio.png" "https://ayemi.org/laboratorio"
```

**Terminal** (Mac):

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --window-size=540,960 --force-device-scale-factor=2 --virtual-time-budget=6000 --screenshot="$PWD/laboratorio.png" "https://ayemi.org/laboratorio"
```

Debe aparecer `laboratorio.png` en tu carpeta. Puede tardar un minuto o más: la página tiene animaciones y Chrome
espera a que terminen de cargar letras e imágenes.

**Importante:** no le pongas el ancla (`#esp32` y las demás) a este comando. Chrome sin interfaz no baja hasta el
expediente antes de la foto y la imagen sale en negro. Para ver un expediente, usa el paso 1.

## 3. Baja el diseño de las placas

Necesitas **Git** instalado. Funciona igual en PowerShell, Git Bash y la Terminal de Mac:

```bash
git clone https://github.com/ayemi-dev/pcb-ayemi.git
cd pcb-ayemi/placas
ls
```

Debes ver una carpeta por placa:

| Carpeta | Placa |
|---|---|
| `entrenamiento-328p` | Chispa |
| `enlace-esp32s3` | Enlace |
| `impulso-stm32` | Impulso |

Abre el proyecto de cada carpeta con **KiCad** (programa libre) para ver el esquema y la placa.
