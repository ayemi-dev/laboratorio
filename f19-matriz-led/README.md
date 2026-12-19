# Una matriz LED 8x8 con MAX7219: ESP32 y MicroPython en Wokwi

Una matriz de 64 LEDs (8 × 8) con su controlador MAX7219, conectada a un ESP32 simulado en [Wokwi](https://wokwi.com/).
Primero dibuja un corazón que late y luego desplaza la palabra «AYEMI». Todo el programa está en [`main.py`](main.py),
en MicroPython, y usa el controlador `max7219.py` del proyecto
[micropython-max7219](https://github.com/mcauser/micropython-max7219) (licencia MIT).

Sigue a la serie de MicroPython de la saga: [`f13-micropython-esp32/`](../f13-micropython-esp32/) (un LED),
[`f14-neopixel-arcoiris/`](../f14-neopixel-arcoiris/) (una tira de LEDs),
[`f15-servo-micropython/`](../f15-servo-micropython/) (un servo) y
[`f16-distancia-ultrasonico/`](../f16-distancia-ultrasonico/) (un sensor de distancia).

**El reto del video:** son 64 LEDs. ¿Cuántos cables crees que usa? Piénsalo antes de leer «Los cinco cables».

## Ábrelo en Wokwi (en el navegador, sin cuenta)

1. Abre un proyecto nuevo de MicroPython con el ESP32: https://wokwi.com/projects/new/micropython-esp32
2. En la pestaña `main.py`, borra el ejemplo y pega [`main.py`](main.py).
3. En la pestaña `diagram.json`, reemplaza todo por [`diagram.json`](diagram.json).
4. Agrega un archivo nuevo al proyecto (menú de las pestañas, «New file…»), llámalo `max7219.py` y pega el
   [`max7219.py`](max7219.py) de esta carpeta. Wokwi copia todos los archivos del proyecto a la placa, así que
   `main.py` puede importarlo.
5. Pulsa el botón verde. La consola escribe `latido` y luego `AYEMI`, y la matriz los dibuja.

## Los cinco cables

| Pin de la matriz | Va al ESP32 | Para qué |
|---|---|---|
| `VCC` (`V+` en Wokwi) | `5V` | Energía |
| `GND` | `GND` | Tierra |
| `DIN` | pin 23 | Datos (MOSI del bus SPI) |
| `CS` | pin 5 | Elige el chip |
| `CLK` | pin 18 | Reloj (SCK del bus SPI) |

Dos son de energía y tres de datos. No hay un cable por LED: el ESP32 le manda al MAX7219 los 64 puntos por el bus
SPI, y el MAX7219 se encarga de prenderlos. Los pines 18 y 23 son los que MicroPython usa por omisión para el SPI por
hardware número 2 del ESP32 (VSPI).

## Cómo funciona

**1. El bus SPI.** `SPI(2, 10_000_000, polarity=1, phase=0, sck=Pin(18), mosi=Pin(23))` abre el bus a 10 MHz, como
en el ejemplo del controlador para el ESP32.

**2. La matriz.** `max7219.Matrix8x8(spi, cs, 1)` crea una pantalla de 8 × 8 con una sola matriz (el `1`). Tiene los
dibujos de `framebuf` de MicroPython: `fill`, `pixel`, `text`, y `show()` manda todo a la matriz.

**3. El corazón.** Cada figura son 8 renglones de 8 ceros y unos. `dibujar()` prende un punto por cada `1` y llama a
`show()`. Alternar `GRANDE` y `CHICO` cada 300 ms hace el latido (seis veces).

**4. AYEMI.** Cada letra de `framebuf` mide 8 × 8 puntos, así que en la matriz cabe una a la vez.
`matriz.text("AYEMI", x, 0, 1)` dibuja el texto empezando en la columna `x`; al bajar `x` de 8 a -40 el texto se
desplaza a la izquierda, un punto cada 70 ms.

## Pruébalo

- **Tu dibujo:** cambia los ceros y unos de `GRANDE` por tu propio dibujo de 8 × 8.
- **Más rápido:** baja el `70` de `time.sleep_ms(70)`.
- **Más tenue:** después de crear `matriz`, agrega `matriz.brightness(2)` (de 0 a 15).
- **Habla con la matriz en vivo (REPL):** haz clic en la consola y pulsa `Ctrl+C`. Mira `comandos.md`.

## Para tomar en cuenta

- **Si el dibujo sale girado o como en espejo:** en `diagram.json`, agrega `"layout": "fc16"` en los `attrs` de la
  matriz. Wokwi tiene dos formas de conectar los LEDs dentro del módulo («parola», la de omisión, y «fc16»); con la
  equivocada, el dibujo se ve girado o en espejo.
- **Versión de MicroPython:** el `env` de `diagram.json` es el de la plantilla de Wokwi. Si Wokwi muestra otro al abrir
  la plantilla, usa el suyo.
- **Con una placa real:** revisa la hoja de datos de tu módulo antes de conectarlo.
- ¿Qué dibujarías tú en 8x8? Cuéntanos en los comentarios del video.

Verificado el 19 de diciembre de 2026 en la documentación oficial de Wokwi y MicroPython y en el repositorio del
controlador.

## Programas y sitios

| Recurso | Enlace |
|---|---|
| Wokwi, proyecto nuevo de MicroPython con el ESP32 | https://wokwi.com/projects/new/micropython-esp32 |
| La matriz con MAX7219 en Wokwi | https://docs.wokwi.com/parts/wokwi-max7219-matrix |
| MicroPython en Wokwi | https://docs.wokwi.com/guides/micropython |
| Controlador `max7219.py` (micropython-max7219, MIT) | https://github.com/mcauser/micropython-max7219 |
| `framebuf` de MicroPython | https://docs.micropython.org/en/latest/library/framebuf.html |
| Clase `SPI` de MicroPython | https://docs.micropython.org/en/latest/library/machine.SPI.html |
| Referencia rápida de MicroPython para el ESP32 | https://docs.micropython.org/en/latest/esp32/quickref.html |
| Video anterior: un sensor de estacionamiento | [`f16-distancia-ultrasonico/`](../f16-distancia-ultrasonico/) |

Ayemi no tiene relación con Wokwi, MicroPython ni el proyecto micropython-max7219.

---
Código: MIT (`max7219.py` es de micropython-max7219, MIT: su aviso de copyright va en
[`LICENCIA-max7219.txt`](LICENCIA-max7219.txt)) ·
Guía: CC BY-SA 4.0 · ¿Tu prototipo necesita su propia placa? Lo construimos: https://ayemi.org/enlaces
