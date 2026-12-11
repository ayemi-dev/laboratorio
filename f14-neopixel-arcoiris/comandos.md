# Un arcoíris en una tira de LEDs · paso a paso

Guía del video. Aquí no hay comandos de terminal: todo se hace en Wokwi, en el navegador. Lo que se copia y pega tal
cual son dos archivos: [`main.py`](main.py) y [`diagram.json`](diagram.json).

## 1. Los pasos en Wokwi

1. wokwi.com/projects/new/micropython-esp32
2. Pega main.py y diagram.json
3. Botón verde: el arcoíris corre

## 2. El programa, línea por línea

| Línea | Qué hace |
|---|---|
| `from machine import Pin` | Trae `Pin`, la clase que maneja los pines |
| `from neopixel import NeoPixel` | Trae el manejador de tiras NeoPixel que ya viene en MicroPython |
| `import time` | Trae las funciones para esperar |
| `N = 16` | Cuántos LEDs tiene la tira |
| `tira = NeoPixel(Pin(2, Pin.OUT), N)` | La tira de 16 LEDs, con sus datos en el pin 2 |
| `def rueda(p):` | Convierte un número en un color de la rueda |
| `p = p % 255` | Deja el número entre 0 y 254 |
| `if p < 85:` … `return (p * 3, 0, 255 - p * 3)` | Tres tramos: de rojo a verde, de verde a azul y de azul a rojo |
| `paso = 0` | Dónde empieza el arcoíris |
| `while True:` | Repite para siempre |
| `for i in range(N):` | Recorre los 16 LEDs |
| `tira[i] = rueda(i * 255 // N + paso)` | A cada LED, su color de la rueda, recorrido por `paso` |
| `tira.write()` | Manda los 16 colores juntos a la tira |
| `paso = (paso + 5) % 255` | Avanza el arcoíris 5 lugares en la rueda |
| `time.sleep_ms(30)` | Espera 30 milisegundos |

## 3. Habla con la tira en vivo (REPL)

Con la simulación corriendo, haz clic en la consola y pulsa `Ctrl+C`. Aparece `>>>`. Escribe, una por línea:

```text
tira.fill((0, 0, 255))
tira.write()
```

Toda la tira se pone azul. Para prender solo el primer LED en rojo:

```text
tira[0] = (255, 0, 0)
tira.write()
```

## 4. Pruébalo

- Cambia `paso + 5` por `paso + 15`: el arcoíris corre más rápido.
- Cambia `N = 16` por `N = 8` y, en `diagram.json`, `"pixels": "16"` por `"pixels": "8"`.
- ¿Qué le pondrías tú a una tira de LEDs: tu cuarto, tu escritorio o tu negocio? Cuéntanos en los comentarios del video.

---
Guía: CC BY-SA 4.0 · Código: MIT
