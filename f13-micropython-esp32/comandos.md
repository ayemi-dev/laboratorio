# Python o C++ en tu primera placa · paso a paso

Guía del video. Aquí no hay comandos de terminal: todo se hace en Wokwi, en el navegador. Lo que se copia y pega tal
cual son dos archivos: [`main.py`](main.py) y [`diagram.json`](diagram.json).

## 1. Los pasos en Wokwi

1. wokwi.com/projects/new/micropython-esp32
2. Pega main.py y diagram.json
3. Botón verde: el LED parpadea

## 2. El programa, línea por línea

| Línea | Qué hace |
|---|---|
| `from machine import Pin` | Trae `Pin`, la clase que maneja los pines |
| `import time` | Trae las funciones para esperar |
| `led = Pin(2, Pin.OUT)` | El pin 2 como salida: ahí va el LED |
| `vuelta = 0` | La cuenta empieza en cero |
| `while True:` | Repite para siempre |
| `vuelta += 1` | Suma una vuelta |
| `led.value(vuelta % 2)` | 1 en las vueltas impares (prende), 0 en las pares (apaga) |
| `print("Vuelta", vuelta, "LED:", vuelta % 2)` | Escribe la vuelta en la consola: `Vuelta 1 LED: 1` |
| `time.sleep_ms(500)` | Espera 500 milisegundos |

## 3. Habla con la placa en vivo (REPL)

Con la simulación corriendo, haz clic en la consola y pulsa `Ctrl+C`. Aparece `>>>`. Escribe, una por línea:

```text
led.value(1)
led.value(0)
```

La primera prende el LED y la segunda lo apaga.

## 4. Lo mismo en C++

[`arduino/sketch.ino`](arduino/sketch.ino) hace lo mismo en 14 líneas de código. Ábrelo en
https://wokwi.com/projects/new/esp32 con [`arduino/diagram.json`](arduino/diagram.json) y compara la salida.

## 5. Pruébalo

- Cambia `500` por `100` en las dos versiones y vuelve a pulsar el botón verde.
- ¿Tu primera placa la programarías en Python o en C++? Cuéntanos por qué en los comentarios del video.

---
Guía: CC BY-SA 4.0 · Código: MIT
