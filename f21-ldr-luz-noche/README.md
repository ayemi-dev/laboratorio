# Una luz de noche con fotorresistencia: ESP32 y MicroPython en Wokwi

Una fotorresistencia (LDR) conectada a un ESP32 simulado en [Wokwi](https://wokwi.com/). Cuando la luz baja de un
umbral, el ESP32 prende un LED, como una lámpara de noche; cuando vuelve la luz, lo apaga. Todo el programa está en
[`main.py`](main.py), en MicroPython, y lee el sensor con el convertidor analógico (`ADC`) del ESP32.

Sigue a la serie de MicroPython de la saga: [`f13-micropython-esp32/`](../f13-micropython-esp32/) (un LED),
[`f14-neopixel-arcoiris/`](../f14-neopixel-arcoiris/) (una tira de LEDs),
[`f15-servo-micropython/`](../f15-servo-micropython/) (un servo) y
[`f16-distancia-ultrasonico/`](../f16-distancia-ultrasonico/) (un sensor de distancia).

**El reto del video:** baja la luz y el LED se prende solo. ¿A cuántos lux crees que se prende? Piénsalo antes de leer
«El umbral».

## Ábrelo en Wokwi (en el navegador, sin cuenta)

1. Abre un proyecto nuevo de MicroPython con el ESP32: https://wokwi.com/projects/new/micropython-esp32
2. En la pestaña `main.py`, borra el ejemplo y pega [`main.py`](main.py).
3. En la pestaña `diagram.json`, reemplaza todo por [`diagram.json`](diagram.json).
4. Pulsa el botón verde. La consola escribe `LED apagado 400 lux` (más o menos).
5. Haz clic en la fotorresistencia y baja su control de luz. Al pasar por debajo de 50 lux, el LED se prende y la
   consola escribe `LED prendido` con los lux que midió. Súbelo otra vez y se apaga.

## Las conexiones

| Pieza | Pin | Va al ESP32 | Para qué |
|---|---|---|---|
| Fotorresistencia | `VCC` | `3V3` | Energía |
| Fotorresistencia | `GND` | `GND` | Tierra |
| Fotorresistencia | `AO` | pin 34 | Salida analógica: el voltaje que lee el `ADC` |
| Resistencia de 220 Ω | `1` y `2` | pin 26 y el LED | Limita la corriente del LED |
| LED blanco | `C` | `GND` | Tierra |

El pin 34 es del bloque 1 del `ADC` del ESP32. El módulo también tiene `DO` (una salida digital con su propio umbral
de voltaje); aquí no se usa: el umbral lo decide el código.

## El umbral

```python
UMBRAL = 50  # lux
```

Con menos de **50 lux**, el LED se prende. Según la tabla de la fotorresistencia de Wokwi, 50 lux es más o menos la
luz de un monitor de computadora medida a un metro; 10 lux es un crepúsculo y 100 lux, la luz de una escalera.

## Cómo funciona

**1. La lectura.** `ADC(Pin(34), atten=ADC.ATTN_11DB)` lee el voltaje del pin 34. `sensor.read_u16()` lo devuelve como
un número de 0 a 65535.

**2. De la lectura a los ohms.** En el módulo, la fotorresistencia está en serie con una resistencia de 10 kΩ, y la
salida `AO` sale de en medio. Con poca luz, la fotorresistencia sube de valor y `AO` sube; con mucha luz, baja. Por eso
`ohms = 10_000 * lectura / (65_535 - lectura)` da el valor de la fotorresistencia (la cuenta supone que el `ADC` mide
de 0 al voltaje con que se alimenta el sensor, 3.3 V).

**3. De los ohms a los lux.** `RL10` (50 kΩ con 10 lux) y `GAMMA` (0.7) son los atributos de la fotorresistencia de
Wokwi, y la cuenta de `leer_lux()` es la misma que trae su documentación.

**4. La decisión.** `oscuro = lux < UMBRAL` y `led.value(oscuro)` prenden o apagan el LED. La consola solo escribe
cuando el LED cambia, con los lux de ese momento.

## Pruébalo

- **Otro umbral:** cambia el `50` de `UMBRAL` y busca en qué punto del control se prende.
- **Pregúntale al sensor en vivo (REPL):** haz clic en la consola y pulsa `Ctrl+C`. Mira `comandos.md`.

## Para tomar en cuenta

- **Versión de MicroPython:** el `env` de `diagram.json` es el de la plantilla de Wokwi. Si Wokwi muestra otro al abrir
  la plantilla, usa el suyo.
- **Con una placa real:** según la referencia de MicroPython para el ESP32, con `ATTN_11DB` el `ADC` mide de 150 mV a
  2450 mV, y una fotorresistencia real no tiene los mismos valores que la de Wokwi. Ajusta `UMBRAL` con tu sensor y
  revisa la hoja de datos de tu módulo antes de conectarlo.
- ¿Dónde pondrías una luz que se prende sola? Cuéntanos en los comentarios del video.

Verificado el 19 de diciembre de 2026 en la documentación oficial de Wokwi y MicroPython.

## Programas y sitios

| Recurso | Enlace |
|---|---|
| Wokwi, proyecto nuevo de MicroPython con el ESP32 | https://wokwi.com/projects/new/micropython-esp32 |
| La fotorresistencia en Wokwi | https://docs.wokwi.com/parts/wokwi-photoresistor-sensor |
| MicroPython en Wokwi | https://docs.wokwi.com/guides/micropython |
| Clase `ADC` de MicroPython | https://docs.micropython.org/en/latest/library/machine.ADC.html |
| Referencia rápida de MicroPython para el ESP32 | https://docs.micropython.org/en/latest/esp32/quickref.html |
| Video anterior: un sensor de estacionamiento | [`f16-distancia-ultrasonico/`](../f16-distancia-ultrasonico/) |

Ayemi no tiene relación con Wokwi ni con MicroPython.

---
Código: MIT · Guía: CC BY-SA 4.0 · ¿Tu prototipo necesita su propia placa? Lo construimos: https://ayemi.org/enlaces
