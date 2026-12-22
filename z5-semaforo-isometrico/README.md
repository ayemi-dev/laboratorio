# Un semáforo, pieza por pieza: ESP32, tres LEDs y MicroPython

Un semáforo de juguete con **un ESP32, tres LEDs de 5 mm, tres resistencias de 220 Ω, una protoboard y cuatro
cables**. Todo el programa está en [`main.py`](main.py): **17 renglones** de MicroPython que prenden verde 3 segundos,
amarillo 1 y rojo 3, y vuelven a empezar.

Es la continuación de [`f13-micropython-esp32/`](../f13-micropython-esp32/) (un LED): aquí son tres, con su
resistencia cada uno.

## Pruébalo en Wokwi (en el navegador, sin cuenta)

1. Abre un proyecto nuevo de MicroPython con el ESP32: https://wokwi.com/projects/new/micropython-esp32
2. En la pestaña `main.py`, borra el ejemplo y pega [`main.py`](main.py). Wokwi lo carga y lo ejecuta solo al iniciar.
3. En la pestaña `diagram.json`, reemplaza todo por [`diagram.json`](diagram.json): el ESP32, tres resistencias de
   220 Ω y tres LEDs (rojo, amarillo y verde).
4. Pulsa el botón verde: verde, amarillo, rojo… para siempre.

## Las piezas

| Pieza | Cuántas | Nota |
|---|---|---|
| Placa ESP32 de desarrollo (tipo DevKitC) | 1 | Trabaja a 3.3 V |
| LED de 5 mm | 3 | Rojo, amarillo y verde |
| Resistencia de 220 Ω | 3 | Una por LED |
| Protoboard (media basta) | 1 | |
| Cables macho a macho | 4 | Rojo, amarillo, verde y negro, por ejemplo |

## El armado en la protoboard

En una protoboard, los cinco agujeros de una fila (de `a` a `e`, y de `f` a `j`) están unidos; el canal del centro los
separa. Los rieles de los costados corren a lo largo.

| Paso | Qué va | De | A |
|---|---|---|---|
| 1 | Cable rojo | Pin **25** del ESP32 | Fila **7**, columna `a` |
| 2 | Cable amarillo | Pin **26** | Fila **12**, columna `a` |
| 3 | Cable verde | Pin **27** | Fila **17**, columna `a` |
| 4 | Resistencias de 220 Ω | `e7`, `e12` y `e17` | `f7`, `f12` y `f17` (cruzan el canal) |
| 5 | LED rojo, amarillo y verde | **Ánodo (+)** en `j7`, `j12` y `j17` | **Cátodo (−)** en el riel azul (−) de ese lado |
| 6 | Cable negro | Riel azul (−) | Pin **GND** del ESP32 |

De arriba abajo quedan rojo, amarillo y verde. El camino de cada luz es: **pin → resistencia → LED → tierra**. Revisa
en la hoja de datos de tu LED cuál pata es el cátodo: si un LED queda al revés, no prende (y no se daña con esta
corriente, pero no hará nada).

**Por qué 25, 26 y 27.** Van seguidos en la placa y son pines de entrada y salida normales. Se evitan los pines de
arranque (0, 2, 5, 12 y 15), los de la memoria flash (6 a 11) y los que solo son de entrada (34 a 39).

## Por qué 220 Ω (la cuenta)

Un LED necesita una resistencia que limite la corriente. La cuenta es la ley de Ohm con el voltaje que «se queda» en el
LED (VF):

```text
I = (3.3 V - VF) / 220 Ω
```

| LED | VF típico a 10 mA | Corriente con 220 Ω | Máximo del LED |
|---|---|---|---|
| Rojo | 1.9 V | (3.3 − 1.9) / 220 = **6.4 mA** | 30 mA |
| Amarillo | 1.95 V | (3.3 − 1.95) / 220 = **6.1 mA** | 30 mA |
| Verde | 2 V | (3.3 − 2) / 220 = **5.9 mA** | 25 mA |

Unos 6 mA: el LED se ve bien y queda muy lejos de su máximo. Un pin del ESP32 puede dar hasta unos 40 mA según su
hoja de datos (menos si muchos pines dan corriente a la vez), y aquí solo hay un LED prendido a la vez. Con un LED de
VF más alto (hasta 2.4 V), la corriente baja a unos 4 mA: sigue prendiendo. La cuenta no incluye la pequeña caída
dentro del pin, así que en la práctica es un poco menos.

Los valores de VF y de corriente máxima son de las hojas de datos de LEDs comunes de 5 mm (Kingbright WP7113ID,
WP7113YD y WP7113GD). **Revisa la hoja de datos de tu LED**: otros colores (azul, blanco) piden más voltaje.

## El código, renglón por renglón

```python
from machine import Pin
import time

rojo = Pin(25, Pin.OUT)
amarillo = Pin(26, Pin.OUT)
verde = Pin(27, Pin.OUT)

def luz(r, a, v, segundos):
    rojo.value(r)
    amarillo.value(a)
    verde.value(v)
    time.sleep(segundos)

while True:
    luz(0, 0, 1, 3)  # verde
    luz(0, 1, 0, 1)  # amarillo
    luz(1, 0, 0, 3)  # rojo
```

| Renglones | Qué hacen |
|---|---|
| 1–2 | Traen `Pin` (los pines) y `time` (el reloj), que ya vienen en MicroPython |
| 4–6 | Cada LED es un pin de **salida**: `Pin(25, Pin.OUT)` |
| 8–12 | `luz(r, a, v, segundos)` pone cada luz en 1 (prendida) o 0 (apagada) con `value()` y espera con `time.sleep()` |
| 14 | `while True:` repite para siempre |
| 15–17 | Verde 3 s, amarillo 1 s, rojo 3 s: un ciclo de 7 segundos |

## La luz del video, en tu computadora

[`simular.py`](simular.py) corre este mismo `main.py` en tu computadora con dos módulos de mentira (`machine` y `time`):
`time.sleep()` no espera, solo adelanta un reloj, así que en un instante sabes qué luz está prendida en cada segundo.
La luz del video se dibujó con esa línea de tiempo. Necesita Python 3.10 o más reciente. Desde esta carpeta:

```text
python simular.py --comprobar
python simular.py --segundos 21 --salida tiempos.json
```

## Para tomar en cuenta

- **Versión de MicroPython:** el `env` de `diagram.json` es el de la plantilla de Wokwi. Si Wokwi muestra otro al abrir
  la plantilla, usa el suyo.
- Es un **semáforo de juguete**: los tiempos son los del programa, no los de un semáforo de la calle.
- ¿Qué le agregarías? Cuéntanos en los comentarios del video.

## Fuentes

- Espressif, *ESP32 Series Datasheet* v5.3 (2026.07): https://documentation.espressif.com/esp32_datasheet_en.pdf
  (tabla 5-2: 3.3 V; tabla 5-3: corriente de salida; tabla 3-1: pines de arranque).
- Espressif, ESP-IDF, GPIO del ESP32: https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/gpio.html
- Kingbright, hojas de datos WP7113ID, WP7113YD y WP7113GD: https://www.kingbrightusa.com/images/catalog/SPEC/WP7113ID.pdf ·
  https://www.kingbrightusa.com/images/catalog/SPEC/WP7113YD.pdf · https://www.kingbrightusa.com/images/catalog/SPEC/WP7113GD.pdf
- MicroPython, referencia rápida del ESP32: https://docs.micropython.org/en/latest/esp32/quickref.html y
  `machine.Pin`: https://docs.micropython.org/en/latest/library/machine.Pin.html
- Wokwi, LED y resistencia: https://docs.wokwi.com/parts/wokwi-led · https://docs.wokwi.com/parts/wokwi-resistor

Verificado el 22 de diciembre de 2026. Ayemi no tiene relación con Espressif, Kingbright ni Wokwi.

---
Guía: CC BY-SA 4.0 · Código: MIT
