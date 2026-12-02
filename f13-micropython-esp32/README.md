# Tu primera placa: ¿en Python o en C++? Un ESP32 con MicroPython en Wokwi

El mismo parpadeo escrito dos veces para un ESP32 simulado en [Wokwi](https://wokwi.com/): un LED en el pin 2 cambia
cada medio segundo y la consola imprime la cuenta de cada vuelta. Una versión está en MicroPython
([`main.py`](main.py), 9 líneas de código) y la otra en el C++ de Arduino ([`arduino/sketch.ino`](arduino/sketch.ino),
14 líneas). Las dos imprimen lo mismo.

> MicroPython es una implementación ligera y eficiente del lenguaje Python 3 que incluye una pequeña parte de su
> biblioteca estándar y está optimizada para correr en microcontroladores y en entornos limitados.
> (Traducción de la definición de [micropython.org](https://micropython.org/).)

## Usar la versión de MicroPython (la del video)

1. Abre un proyecto nuevo de MicroPython con el ESP32: https://wokwi.com/projects/new/micropython-esp32 (sin iniciar
   sesión).
2. En la pestaña `main.py`, borra el ejemplo y pega [`main.py`](main.py). Wokwi lo carga y lo ejecuta solo al iniciar.
3. En la pestaña `diagram.json`, reemplaza todo por [`diagram.json`](diagram.json): ESP32, resistencia de 220 Ω y LED
   rojo en el pin 2.
4. Pulsa el botón verde. El LED parpadea y la consola imprime:

```text
Vuelta 1 LED: 1
Vuelta 2 LED: 0
Vuelta 3 LED: 1
```

Con la simulación corriendo, haz clic en la consola y pulsa `Ctrl+C`: `main.py` se detiene y entras al REPL de
MicroPython (el indicador `>>>`), donde puedes darle órdenes en vivo, una por línea:

```text
led.value(1)
led.value(0)
```

## Usar la versión de Arduino (C++)

1. Abre un proyecto nuevo de ESP32 con Arduino: https://wokwi.com/projects/new/esp32
2. Pega [`arduino/sketch.ino`](arduino/sketch.ino) en `sketch.ino` y reemplaza `diagram.json` por
   [`arduino/diagram.json`](arduino/diagram.json) (el mismo circuito, sin el entorno de MicroPython).
3. Pulsa el botón verde: el monitor serie imprime las mismas líneas.

## Las dos versiones, lado a lado

| Paso | MicroPython (`main.py`) | Arduino en C++ (`sketch.ino`) |
|---|---|---|
| El pin como salida | `led = Pin(2, Pin.OUT)` | `pinMode(2, OUTPUT);` dentro de `setup()` |
| Abrir la consola | No hace falta: el REPL ya está en UART0 a 115200 baudios | `Serial.begin(115200);` |
| Prender o apagar | `led.value(vuelta % 2)` | `digitalWrite(2, vuelta % 2);` |
| Imprimir la vuelta | Un `print(...)` | Tres `Serial.print(...)` y un `Serial.println(...)` |
| Esperar medio segundo | `time.sleep_ms(500)` | `delay(500);` |
| Repetir | `while True:` | `loop()` se repite sola |

`vuelta % 2` vale 1 en las vueltas impares y 0 en las pares: así el LED se alterna sin leer el pin (la documentación
de MicroPython dice que leer un pin de salida da un resultado indefinido).

Arduino convierte el sketch en un programa de C++ antes de compilarlo; en el ESP32 lo hace el núcleo de Arduino para
ESP32 de Espressif.

## Para tomar en cuenta

- **Versión de MicroPython:** el `env` de `diagram.json` es el de la plantilla de Wokwi. Si Wokwi muestra otro al abrir
  la plantilla, usa el suyo.
- **En la placa física:** el LED va con su resistencia del pin 2 a GND, igual que en la simulación.
- ¿Tu primera placa la programarías en Python o en C++? Cuéntanos por qué en los comentarios del video.

Verificado el 2 de diciembre de 2026 en la documentación oficial de MicroPython, Wokwi, Arduino y Espressif.

## Programas y sitios

| Recurso | Enlace |
|---|---|
| Wokwi, proyecto nuevo de MicroPython con el ESP32 | https://wokwi.com/projects/new/micropython-esp32 |
| Wokwi, proyecto nuevo de ESP32 con Arduino | https://wokwi.com/projects/new/esp32 |
| Guía de MicroPython de Wokwi | https://docs.wokwi.com/guides/micropython |
| El ESP32 en Wokwi | https://docs.wokwi.com/guides/esp32 |
| Referencia rápida de MicroPython para el ESP32 | https://docs.micropython.org/en/latest/esp32/quickref.html |
| El REPL de MicroPython | https://docs.micropython.org/en/latest/reference/repl.html |
| Cómo Arduino convierte el sketch en C++ | https://docs.arduino.cc/arduino-cli/sketch-build-process/ |
| Núcleo de Arduino para ESP32 (Espressif) | https://docs.espressif.com/projects/arduino-esp32/en/latest/ |
| Video anterior con MicroPython: la Pico | [`f4-pico-micropython/`](../f4-pico-micropython/) |
| Video anterior de la saga: la OLED | [`f12-termometro-oled/`](../f12-termometro-oled/) |

Ayemi no tiene relación con Wokwi, MicroPython, Arduino ni Espressif.

---
Código: MIT · Guía: CC BY-SA 4.0 · ¿Tu prototipo necesita su propia placa? Lo construimos: https://ayemi.org/enlaces
