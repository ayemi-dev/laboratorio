# Un sensor de estacionamiento: HC-SR04, ESP32 y MicroPython en Wokwi

Un sensor de distancia por ultrasonido (HC-SR04) y un LED rojo conectados a un ESP32 simulado en
[Wokwi](https://wokwi.com/). Acercas el objeto y, cuando queda a menos de 20 cm, se prende el rojo, como el sensor de
estacionamiento de un auto. Todo el programa está en [`main.py`](main.py), en MicroPython: el ESP32 dispara el sensor,
mide cuánto dura el pulso del eco y lo pasa a centímetros.

Sigue a tres videos de la saga: [`f13-micropython-esp32/`](../f13-micropython-esp32/) pasó el ESP32 a MicroPython con
un LED, [`f14-neopixel-arcoiris/`](../f14-neopixel-arcoiris/) prendió una tira de LEDs y
[`f15-servo-micropython/`](../f15-servo-micropython/) movió un servo con una perilla. Ahora el ESP32 mide distancias.

**El reto del video:** ¿a cuántos centímetros se prende el rojo? Pruébalo antes de leer la respuesta, al final de
«Cómo funciona».

## Ábrelo en Wokwi (en el navegador, sin cuenta)

1. Abre un proyecto nuevo de MicroPython con el ESP32: https://wokwi.com/projects/new/micropython-esp32
2. En la pestaña `main.py`, borra el ejemplo y pega [`main.py`](main.py). Wokwi lo carga y lo ejecuta solo al iniciar.
3. En la pestaña `diagram.json`, reemplaza todo por [`diagram.json`](diagram.json): el ESP32, el sensor
   (`wokwi-hc-sr04`) con `TRIG` en el pin 5 y `ECHO` en el pin 18, y un LED rojo (`wokwi-led`) con su resistencia de
   220 Ω en el pin 26.
4. Pulsa el botón verde. La consola escribe la distancia.

**Cómo cambiar la distancia:** con la simulación corriendo, haz clic sobre el sensor y mueve la barra deslizante. Va de
2 cm a 400 cm; el circuito empieza en 40 cm.

## Cómo funciona, en tres pasos

**1. Disparar el sensor.** `disparo.on()`, `time.sleep_us(10)` y `disparo.off()` ponen el pin `TRIG` en alto 10
microsegundos: así empieza una medición.

**2. Medir el eco.** `time_pulse_us(eco, 1, 30_000)` espera a que el pin `ECHO` se ponga en alto y devuelve cuánto
duró ese pulso, en microsegundos. Si no llega en 30 000 µs, devuelve un número negativo y el programa no hace nada en
esa vuelta.

**3. Pasarlo a centímetros y decidir.** Según Wokwi, la distancia en centímetros es el pulso entre 58:
`cm = pulso // 58`. Luego `rojo.value(cm < 20)` prende el LED si la distancia es menor que 20 y lo apaga si no. El
programa solo escribe en la consola cuando la distancia cambia, y espera 100 ms entre una medición y la siguiente.

**La respuesta del reto:** el rojo se prende **a menos de 20 cm**. Como `cm` es un número entero, la primera distancia
con el rojo prendido que escribe la consola es la que viste en el video.

## Pruébalo

- **Otro límite:** cambia el `20` de `rojo.value(cm < 20)` por `50`.
- **Al revés:** `rojo.value(cm >= 20)` prende el rojo cuando el camino está libre.
- **Tres zonas:** suma un LED verde en otro pin y préndelo cuando `cm >= 50`.
- **Habla con el LED en vivo (REPL):** haz clic en la consola y pulsa `Ctrl+C`. Aparece `>>>`. Escribe `rojo.on()` y
  luego `rojo.off()`.

## Para tomar en cuenta

- **Versión de MicroPython:** el `env` de `diagram.json` es el de la plantilla de Wokwi. Si Wokwi muestra otro al abrir
  la plantilla, usa el suyo.
- **Con una placa real:** Wokwi marca el pin `VCC` del sensor como 5 V, y según la documentación de MicroPython el
  voltaje máximo de los pines de entrada del ESP32 es 3.6 V. Revisa la hoja de datos de tu sensor antes de conectar
  `ECHO` directo al ESP32. El pin 5 del ESP32 real también interviene en el arranque: si te da problemas, usa otro pin
  de salida.
- ¿Dónde usarías un sensor de distancia? Cuéntanos en los comentarios del video.

Verificado el 10 de diciembre de 2026 en la documentación oficial de MicroPython y Wokwi.

## Programas y sitios

| Recurso | Enlace |
|---|---|
| Wokwi, proyecto nuevo de MicroPython con el ESP32 | https://wokwi.com/projects/new/micropython-esp32 |
| El sensor HC-SR04 en Wokwi | https://docs.wokwi.com/parts/wokwi-hc-sr04 |
| El LED en Wokwi | https://docs.wokwi.com/parts/wokwi-led |
| `time_pulse_us` en MicroPython | https://docs.micropython.org/en/latest/library/machine.html |
| Clase `Pin` de MicroPython | https://docs.micropython.org/en/latest/library/machine.Pin.html |
| Referencia rápida de MicroPython para el ESP32 | https://docs.micropython.org/en/latest/esp32/quickref.html |
| Video anterior: un servo que sigue a la perilla | [`f15-servo-micropython/`](../f15-servo-micropython/) |

Ayemi no tiene relación con Wokwi ni con MicroPython.

---
Código: MIT · Guía: CC BY-SA 4.0 · ¿Tu prototipo necesita su propia placa? Lo construimos: https://ayemi.org/enlaces
