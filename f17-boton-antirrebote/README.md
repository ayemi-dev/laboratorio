# Lo presioné una vez y contó de más: antirrebote con MicroPython en Wokwi

Un botón y dos pantallas de 7 segmentos conectados a un ESP32 simulado en [Wokwi](https://wokwi.com/). Las dos
pantallas cuentan las pulsaciones del **mismo** botón: la de la izquierda suma uno cada vez que el pin baja; la de la
derecha solo cuenta cuando el botón lleva más de 50 ms quieto. Presionas una vez y la izquierda marca de más; la
derecha marca 1. Todo el programa está en [`main.py`](main.py), en MicroPython, sin librerías extra.

Sigue a cuatro videos de la saga: [`f13-micropython-esp32/`](../f13-micropython-esp32/) pasó el ESP32 a MicroPython
con un LED, [`f14-neopixel-arcoiris/`](../f14-neopixel-arcoiris/) prendió una tira de LEDs,
[`f15-servo-micropython/`](../f15-servo-micropython/) movió un servo con una perilla y
[`f16-distancia-ultrasonico/`](../f16-distancia-ultrasonico/) midió distancias. Ahora, un botón que se ve contar.

**El reto del video:** lo presioné UNA vez, ¿por qué contó de más? Pruébalo antes de leer la respuesta, al final de
«Cómo funciona».

## Ábrelo en Wokwi (en el navegador, sin cuenta)

1. Abre un proyecto nuevo de MicroPython con el ESP32: https://wokwi.com/projects/new/micropython-esp32
2. En la pestaña `main.py`, borra el ejemplo y pega [`main.py`](main.py). Wokwi lo carga y lo ejecuta solo al iniciar.
3. En la pestaña `diagram.json`, reemplaza todo por [`diagram.json`](diagram.json): el ESP32, dos pantallas de 7
   segmentos (`wokwi-tm1637-7segment`, con CLK y DIO) y un botón (`wokwi-pushbutton`) en el pin 4.
4. Pulsa el botón verde y luego presiona el botón rojo del circuito. La consola escribe las dos cuentas.

## Cómo funciona, en tres pasos

**1. El botón.** `Pin(4, Pin.IN, Pin.PULL_UP)` deja el pin 4 en 1 mientras el botón está suelto; al presionarlo, el
botón lo une a tierra y el pin pasa a 0.

**2. Contar sin filtro (pantalla de la izquierda).** `boton.irq(al_bajar, Pin.IRQ_FALLING)` llama a `al_bajar` cada
vez que el pin baja de 1 a 0, y `al_bajar` suma uno a `crudas`.

**3. Contar con antirrebote (pantalla de la derecha).** En cada vuelta, el programa lee el botón y guarda con
`time.ticks_ms()` el momento del último cambio. `time.ticks_diff(ahora, cambio)` dice cuántos milisegundos lleva
quieto. Solo cuando lleva más de 50 ms quieto en un valor nuevo lo acepta, y si ese valor es 0 (presionado), suma uno a
`limpias`.

**La respuesta del reto:** el **rebote**. Un botón mecánico no cierra limpio: sus contactos se separan y se vuelven a
juntar muchas veces en más o menos un milisegundo, y Wokwi lo simula. Cada una de esas bajadas dispara `al_bajar`. Por
eso la pantalla de la izquierda cuenta de más y la de la derecha, que espera 50 ms de calma, cuenta 1.

## Pruébalo

- **Sin rebote:** en `diagram.json`, agrega `"bounce": "0"` a los `attrs` del botón. Las dos pantallas cuentan igual.
- **Otra espera:** cambia el `50` de `quieto > 50` por `5` o por `500` y presiona rápido varias veces. ¿Cuál se queda
  corto y cuál se salta pulsaciones?
- **Cuenta al soltar:** cambia `if estable == 0:` por `if estable == 1:`.
- **Habla con las pantallas en vivo (REPL):** haz clic en la consola y pulsa `Ctrl+C`. Aparece `>>>`. Escribe
  `mostrar(sin_filtro, 8)` y luego `mostrar(con_filtro, 7)`.

## Para tomar en cuenta

- **Las pantallas cuentan del 0 al 9999:** muestran la cifra completa; el ensayo anterior de Wokwi midió de 22 a 26 bajadas por clic.
- **Versión de MicroPython:** el `env` de `diagram.json` es el de la plantilla de Wokwi. Si Wokwi muestra otro al abrir
  la plantilla, usa el suyo.
- **Con una placa real:** consulta la alimentación y niveles de señal del módulo TM1637.
- ¿Qué botón de tu casa crees que tiene antirrebote? Cuéntanos en los comentarios del video.

Verificado el 19 de diciembre de 2026 en la documentación oficial de MicroPython y Wokwi.

## Programas y sitios

| Recurso | Enlace |
|---|---|
| Wokwi, proyecto nuevo de MicroPython con el ESP32 | https://wokwi.com/projects/new/micropython-esp32 |
| El botón en Wokwi (y su rebote) | https://docs.wokwi.com/parts/wokwi-pushbutton |
| La pantalla de 7 segmentos en Wokwi | https://docs.wokwi.com/parts/wokwi-tm1637-7segment |
| Clase `Pin` de MicroPython (`irq`, `PULL_UP`) | https://docs.micropython.org/en/latest/library/machine.Pin.html |
| `time.ticks_ms` y `time.ticks_diff` | https://docs.micropython.org/en/latest/library/time.html |
| Antirrebote en la documentación de MicroPython | https://docs.micropython.org/en/latest/pyboard/tutorial/debounce.html |
| Referencia rápida de MicroPython para el ESP32 | https://docs.micropython.org/en/latest/esp32/quickref.html |
| Video anterior: un sensor de estacionamiento | [`f16-distancia-ultrasonico/`](../f16-distancia-ultrasonico/) |

Ayemi no tiene relación con Wokwi ni con MicroPython.

---
Código: MIT · Guía: CC BY-SA 4.0 · ¿Tu prototipo necesita su propia placa? Lo construimos: https://ayemi.org/enlaces
