# Comandos · Unboxing de proyectos

Funciona en **PowerShell** o **Git Bash** (Windows) y en la **Terminal** de Mac y Linux. Cada comando va en su propia
línea: cópialo y pégalo tal cual. Necesitas **Python 3.10 o más nuevo** y **Google Chrome**.

## 0. Revisa que tienes Python

```bash
python --version
```

Debe responder `Python 3.10` o más nuevo (en Mac y Linux, usa `python3` en lugar de `python` en todos los pasos). Entra
a la carpeta donde guardaste `capturar_tarjetas.py`.

## 1. Un entorno aparte para no tocar tu Python

```bash
python -m venv .venv
```

Actívalo con la línea de tu terminal:

```powershell
.venv\Scripts\Activate.ps1
```

```bash
source .venv/Scripts/activate
```

```bash
source .venv/bin/activate
```

La primera es para PowerShell; la segunda, para Git Bash; la tercera, para Mac y Linux. Luego instala Playwright:

```bash
python -m pip install playwright
```

El script usa el Chrome que ya tienes. Si no tienes Chrome, descarga el navegador de Playwright:

```bash
python -m playwright install chromium
```

## 2. Captura la galería

```bash
python capturar_tarjetas.py
```

Tarda menos de un minuto. Debe terminar así (las cifras son las del día en que lo corras):

```text
cifra · 4 proyectos publicados
cifra · 3 demos del laboratorio
cifra · 4 más en el taller
01 · CASO DE CLIENTE · Un sitio que explica la rectificación industrial de ITA en dos idiomas
02 · PROYECTO DEMOSTRATIVO · Una caja de tienda que sigue vendiendo sin internet
03 · PROYECTO DEMOSTRATIVO · Integrador de sistemas con webhooks y colas
04 · PROYECTO DEMOSTRATIVO · Una tienda donde venden varios negocios y el pago se reparte solo
05 · Demo en pruebas · Una API pública con contrato, llaves y límites · 154 pruebas · 37 recorridos e2e
06 · Demo en pruebas · Reservas con pago y recordatorio por WhatsApp · 363 pruebas automatizadas
07 · En construcción · Un medidor de consumo eléctrico con ESP32 · Firmware, broker y panel listos
08 · En construcción · Facturación electrónica CFDI 4.0 · 740 pruebas · 96 % de cobertura
OK: 8 tarjetas en capturas
```

Las imágenes y `tarjetas.json` quedan en la carpeta `capturas`.

## 3. Con otra página o en otra carpeta

```bash
python capturar_tarjetas.py --url https://ayemi.org/proyectos --salida mis-capturas
```

Cambia la dirección por la de tu galería; sus tarjetas deben usar la clase `luz-tarjeta`.

## 4. Al terminar

```bash
deactivate
```

Cierra el entorno. Para quitarlo del todo, borra la carpeta `.venv`.
