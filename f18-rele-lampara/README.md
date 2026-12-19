# Un foco que prende con un relé: ESP32 y MicroPython en Wokwi

Un ESP32 simulado en [Wokwi](https://wokwi.com/) prende y apaga un foco con un relé cada vez que presionas un botón.
El botón hace de aplauso: Wokwi no trae micrófono entre sus piezas, así que no lo inventamos. Todo el programa está en
[`main.py`](main.py), en MicroPython.

> **Corriente de casa: solo con supervisión y protección; aquí es simulación.** En este circuito el «foco» es un LED
> amarillo que toma 5 V de la placa simulada. Nada de esta guía se conecta a la corriente de tu casa.

Sigue a cuatro videos de la saga: [`f13-micropython-esp32/`](../f13-micropython-esp32/) pasó el ESP32 a MicroPython
con un LED, [`f14-neopixel-arcoiris/`](../f14-neopixel-arcoiris/) prendió una tira de LEDs,
[`f15-servo-micropython/`](../f15-servo-micropython/) movió un servo y
[`f16-distancia-ultrasonico/`](../f16-distancia-ultrasonico/) midió distancias. Ahora el ESP32 manda sobre otro
circuito.

**El reto del video:** el ESP32 da 3.3 V. ¿Cómo prende un foco de casa? Piénsalo antes de leer «Cómo funciona».

## Ábrelo en Wokwi (en el navegador, sin cuenta)

1. Abre un proyecto nuevo de MicroPython con el ESP32: https://wokwi.com/projects/new/micropython-esp32
2. En la pestaña `main.py`, borra el ejemplo y pega [`main.py`](main.py). Wokwi lo carga y lo ejecuta solo al iniciar.
3. En la pestaña `diagram.json`, reemplaza todo por [`diagram.json`](diagram.json): el ESP32, un botón verde
   (`wokwi-pushbutton`) en el pin 4, un módulo de relé (`wokwi-relay-module`) con su entrada `IN` en el pin 26, y el
   foco (un `wokwi-led` amarillo con su resistencia de 220 Ω) conectado a los contactos `COM` y `NO` del relé.
4. Pulsa el botón verde de Wokwi para iniciar. La consola escribe `foco: apagado`.
5. Haz clic en el botón **aplauso** del circuito: el relé cambia y el foco prende. Otro clic, y se apaga.

## Cómo funciona, en tres pasos

**1. El botón hace de aplauso.** `Pin(4, Pin.IN, Pin.PULL_UP)` deja el pin 4 en 1 mientras nadie presiona; el botón
lo une a tierra y lo baja a 0. `if antes == 1 and ahora == 0:` reconoce el momento exacto en que lo presionas.

**2. Cada pulsación cambia el estado.** `prendido = not prendido` pasa de apagado a prendido o al revés, y
`rele.value(prendido)` pone el pin 26 en 1 o en 0. La consola escribe el estado nuevo.

**3. El relé es el que prende el foco.** El pin 26 solo manda una señal de 3.3 V a la entrada `IN` del relé. El relé es
un interruptor movido por esa señal: une `COM` con `NO` y cierra **otro circuito**, el del foco. La corriente del foco
pasa por `COM` y `NO`, no por el pin del ESP32.

**La respuesta del reto:** el ESP32 no prende el foco; prende un relé, y el relé cierra el circuito del foco. Así los
3.3 V del ESP32 quedan de un lado y la carga del otro.

## Pruébalo

- **Al revés:** cambia el foco de `NO` a `NC` en `diagram.json`. Ahora queda prendido cuando el relé está en reposo.
- **Un aplauso más largo:** cambia `time.sleep_ms(200)` por `time.sleep_ms(1000)` y presiona varias veces seguidas.
- **Habla con el relé en vivo (REPL):** haz clic en la consola y pulsa `Ctrl+C`. Aparece `>>>`. Escribe `rele.on()` y
  luego `rele.off()`.

## Para tomar en cuenta

- **El atributo `"transistor": "npn"` del relé:** en la simulación real de Wokwi, `"npn"` (active-high) hace que `IN` en alto una `COM` con `NO` (y `IN` en bajo una `COM` con `NC`). Por eso el foco va en `NO` y prende cuando el pin 26 está en 1.
- **El rebote del botón:** Wokwi simula el rebote de los botones por omisión. En `diagram.json` va apagado
  (`"bounce": "0"`) y, además, el programa espera 200 ms después de cada pulsación. Un botón real rebota: deja esa
  espera.
- **Con una placa real:** el pin `3V3` del ESP32-DevKitC es su alimentación de 3.3 V y, según la documentación de
  MicroPython, el voltaje máximo de los pines de entrada del ESP32 es 3.6 V. Revisa la hoja de datos de tu módulo de
  relé antes de conectarlo. **Corriente de casa: solo con supervisión y protección; aquí es simulación.**
- **Versión de MicroPython:** el `env` de `diagram.json` es el de la plantilla de Wokwi. Si Wokwi muestra otro al abrir
  la plantilla, usa el suyo.
- ¿Qué aparato de tu casa automatizarías primero? Cuéntanos en los comentarios del video.

Verificado el 19 de diciembre de 2026 en la documentación oficial de MicroPython, Wokwi y Espressif.

## Programas y sitios

| Recurso | Enlace |
|---|---|
| Wokwi, proyecto nuevo de MicroPython con el ESP32 | https://wokwi.com/projects/new/micropython-esp32 |
| El módulo de relé en Wokwi | https://docs.wokwi.com/parts/wokwi-relay-module |
| El botón en Wokwi | https://docs.wokwi.com/parts/wokwi-pushbutton |
| El LED en Wokwi | https://docs.wokwi.com/parts/wokwi-led |
| Clase `Pin` de MicroPython | https://docs.micropython.org/en/latest/library/machine.Pin.html |
| Referencia rápida de MicroPython para el ESP32 | https://docs.micropython.org/en/latest/esp32/quickref.html |
| ESP32-DevKitC, guía de Espressif | https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html |
| Video anterior: un sensor de estacionamiento | [`f16-distancia-ultrasonico/`](../f16-distancia-ultrasonico/) |

Ayemi no tiene relación con Wokwi, MicroPython ni Espressif.

---
Código: MIT · Guía: CC BY-SA 4.0 · ¿Tu prototipo necesita su propia placa? Lo construimos: https://ayemi.org/enlaces
