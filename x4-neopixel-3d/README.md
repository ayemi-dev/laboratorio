# Esto lo hacen 10 líneas: un arcoíris en 30 LEDs con MicroPython (y su render en Blender)

Una tira de 30 LEDs NeoPixel conectada a un ESP32, con un arcoíris que corre sin parar. Todo el programa está en
[`main.py`](main.py): **10 líneas** de MicroPython, con el módulo `neopixel` que ya trae MicroPython. Un solo pin del
ESP32 maneja los 30 LEDs.

En el video, la placa y la tira son un render 3D hecho con Blender. Los colores de cada cuadro no se inventaron:
[`colores.py`](colores.py) ejecuta este mismo `main.py` en tu computadora y guarda lo que el programa le manda a la tira
en cada cuadro.

Es el rediseño de [`f14-neopixel-arcoiris/`](../f14-neopixel-arcoiris/), que hizo un arcoíris de 16 LEDs con 25 líneas.

## El programa

```python
from machine import Pin
import neopixel, time
tira = neopixel.NeoPixel(Pin(2, Pin.OUT), 30)
def luz(x):
    return max(0, 250 - abs(x % 750 - 250))
while True:
    for i in range(30):
        x = i * 25 + time.time_ns() // 4000000
        tira[i] = (luz(x), luz(x-250), luz(x-500))
    tira.write()
```

## Ábrelo en Wokwi (en el navegador, sin cuenta)

1. Abre un proyecto nuevo de MicroPython con el ESP32: https://wokwi.com/projects/new/micropython-esp32
2. En la pestaña `main.py`, borra el ejemplo y pega [`main.py`](main.py). Wokwi lo carga y lo ejecuta solo al iniciar.
3. En la pestaña `diagram.json`, reemplaza todo por [`diagram.json`](diagram.json): el ESP32 y una tira de 30 LEDs
   (`wokwi-led-strip`) con su entrada de datos `DIN` en el pin 2.
4. Pulsa el botón verde: el arcoíris corre por la tira.

## Cómo funciona

**La tira.** `neopixel.NeoPixel(Pin(2, Pin.OUT), 30)` crea la tira de 30 LEDs sobre el pin 2. Cada LED se escribe como
un elemento de una lista, con una tupla `(rojo, verde, azul)`.

**El color: tres ondas.** `luz(x)` es una onda en triángulo: sube de 0 a 250, baja a 0 y se repite cada 750 lugares.
Cada LED toma tres de esas ondas desfasadas un tercio (`x`, `x-250` y `x-500`): el rojo, el verde y el azul. Entre las
tres siempre suman 250, así que la tira brilla pareja.

**El lugar de cada LED.** Los LEDs están separados 25 lugares: 30 × 25 = 750, un arcoíris completo de punta a punta.

**El reloj.** `time.time_ns()` da los nanosegundos como un número entero; dividido entre 4000000 cuenta de 4 en 4
milisegundos. El arcoíris avanza 250 lugares por segundo y da una vuelta cada 3 segundos, sin importar qué tan rápido
gire el ciclo.

**Todo junto.** Cambiar `tira[i]` no prende nada todavía: `tira.write()` manda los 30 colores juntos a la tira.

¿Por qué no `time.ticks_ms()`? La documentación de MicroPython dice que ese contador da la vuelta y que sus valores solo
se usan con `time.ticks_diff()` o `time.ticks_add()`. `time.time_ns()` es un entero normal: se puede dividir sin
sorpresas.

## Los colores del render (en tu computadora)

[`colores.py`](colores.py) carga `main.py` tal cual, con tres módulos de mentira (`machine`, `neopixel` y `time`): el
reloj de mentira avanza exactamente un cuadro de video en cada `tira.write()` y el script guarda los 30 colores. Necesita
Python 3.10 o más reciente. Desde esta carpeta:

```text
python colores.py --fps 30 --segundos 3 --salida colores.json
```

Sale `colores.json` con 90 cuadros: el cuadro 90 sería igual al 0, porque el arcoíris da una vuelta cada 3 segundos.

## El render

El escenario y las cinco cámaras se construyen con [escena.py](escena.py) en Blender 5.3.0 (Eevee, OpenGL). Los colores se generan con [colores.py](colores.py), que ejecuta el programa real. La [línea de tiempo](linea_tiempo.json) fija los cortes de los 33 segundos.

Desde esta carpeta:

```text
python colores.py --fps 30 --segundos 33 --salida colores-30.json
blender -b --factory-startup --gpu-backend opengl -P escena.py -- --toma auto --ancho 540 --alto 960 --fps 15 --muestras 2 --sin-desenfoque --colores colores-30.json --linea linea_tiempo.json --salida render
```

Se generan 417 PNG en una sesión: A 246, B 84, C 85, D 1 y E 1. D y E se animan después con zoom y paneo de FFmpeg. El proceso puede reanudarse con el mismo comando, que omite los cuadros existentes con proyección registrada. El montaje final es vertical, 1080 × 1920, 30 fps, con duplicación de los cuadros de movimiento a 15 fps, código real y narración.
## Habla con la tira en vivo (REPL)

Con la simulación corriendo, haz clic en la consola de abajo y pulsa `Ctrl+C`: `main.py` se detiene y aparece `>>>`.
Escribe, una por línea:

```text
tira.fill((0, 0, 250))
tira.write()
```

Toda la tira se pone azul.

## Pruébalo

- **Más rápido o más lento:** cambia el `4000000` (más chico, más rápido).
- **Un arcoíris más corto:** cambia el `25` de `i * 25` por `50`: caben dos arcoíris en la tira.
- **Otra tira:** cambia los dos `30` y el atributo `"pixels"` de `diagram.json` al mismo número.

## Para tomar en cuenta

- **Versión de MicroPython:** el `env` de `diagram.json` es el de la plantilla de Wokwi. Si Wokwi muestra otro al abrir
  la plantilla, usa el suyo.
- **Con una tira física:** revisa en la hoja de datos de tu tira qué voltaje y cuánta corriente pide antes de conectarla
  al ESP32. En la simulación la tira toma la alimentación del pin `3V3`.
- ¿Qué color le pondrías a tu escritorio? Cuéntanos en los comentarios del video.

Verificado el 20 de diciembre de 2026 en la documentación oficial de MicroPython (actualizada el 16 de diciembre de
2026), de Wokwi y de Blender.
