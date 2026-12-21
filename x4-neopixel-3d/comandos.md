# Esto lo hacen 10 líneas · paso a paso

Guía del video. La placa se prueba en Wokwi, en el navegador: lo que se copia y pega tal cual son dos archivos,
[`main.py`](main.py) y [`diagram.json`](diagram.json).

## 1. Los pasos en Wokwi

1. wokwi.com/projects/new/micropython-esp32
2. Pega main.py y diagram.json
3. Botón verde: el arcoíris corre

## 2. Las 10 líneas, una por una

| Línea | Qué hace |
|---|---|
| `from machine import Pin` | Trae `Pin`, la clase que maneja los pines |
| `import neopixel, time` | Trae el manejador de tiras NeoPixel y el reloj, que ya vienen en MicroPython |
| `tira = neopixel.NeoPixel(Pin(2, Pin.OUT), 30)` | La tira de 30 LEDs, con sus datos en el pin 2 |
| `def luz(x):` | Una onda en triángulo para un canal de color |
| `return max(0, 250 - abs(x % 750 - 250))` | Sube de 0 a 250, baja a 0 y se repite cada 750 lugares |
| `while True:` | Repite para siempre |
| `for i in range(30):` | Recorre los 30 LEDs |
| `x = i * 25 + time.time_ns() // 4000000` | El lugar del LED en el arcoíris: 25 lugares por LED, más lo que avanzó el reloj |
| `tira[i] = (luz(x), luz(x-250), luz(x-500))` | Rojo, verde y azul: la misma onda, desfasada un tercio |
| `tira.write()` | Manda los 30 colores juntos a la tira |

## 3. Habla con la tira en vivo (REPL)

Con la simulación corriendo, haz clic en la consola y pulsa `Ctrl+C`. Aparece `>>>`. Escribe, una por línea:

```text
tira.fill((0, 0, 250))
tira.write()
```

Para prender solo el primer LED en rojo:

```text
tira[0] = (250, 0, 0)
tira.write()
```

## 4. Los colores del render, en tu computadora

Desde la carpeta de la guía, con Python 3.10 o más reciente:

```text
python colores.py --fps 30 --segundos 3 --salida colores.json
```

## 5. Pruébalo

- Cambia `4000000` por `2000000`: el arcoíris corre al doble de velocidad.
- Cambia `i * 25` por `i * 50`: caben dos arcoíris en la tira.
- ¿Qué color le pondrías a tu escritorio? Cuéntanos en los comentarios del video.

---
Guía: CC BY-SA 4.0 · Código: MIT
