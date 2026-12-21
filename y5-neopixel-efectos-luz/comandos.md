# Cinco efectos de luz · paso a paso

Guía del video. La placa se prueba en Wokwi, en el navegador: lo que se copia y pega tal cual son dos archivos,
[`main.py`](main.py) y [`diagram.json`](diagram.json).

## 1. Los pasos en Wokwi

1. wokwi.com/projects/new/micropython-esp32
2. Pega main.py y diagram.json
3. Botón verde: un efecto nuevo cada 5 segundos

## 2. Lo que va antes de los efectos

| Renglón | Qué hace |
|---|---|
| `from machine import Pin` | Trae `Pin`, la clase que maneja los pines |
| `import neopixel, time` | Trae el manejador de tiras NeoPixel y el reloj, que ya vienen en MicroPython |
| `N = 60` | El número de LEDs |
| `tira = neopixel.NeoPixel(Pin(2, Pin.OUT), N)` | La tira de 60 LEDs, con sus datos en el pin 2 |
| `def rueda(x):` | Convierte un número de 0 a 767 en un color del arcoíris |
| `def azar(n):` | Da un número de 0 a 255 que parece al azar, siempre el mismo para el mismo `n` |

## 3. Los cinco efectos (tres renglones cada uno)

```python
def arcoiris(i, f):
    x = i * 768 // N + f * 12
    return rueda(x)
```

```python
def persecucion(i, f):
    b = (i - f // 3) % 4 == 0
    return (0, 190 * b, 255 * b)
```

```python
def respiracion(i, f):
    b = abs(f * 6 % 510 - 255)
    return (b // 4, b // 3, b)
```

```python
def fuego(i, f):
    a = azar(i + f // 3 * N) | 96
    return (a, a * a // 400, 0)
```

```python
def meteorito(i, f):
    k = max(0, 15 - (f - i) % 80)
    return (k * 17, k * k, k * 17)
```

## 4. El ciclo

| Renglón | Qué hace |
|---|---|
| `t0 = time.time_ns()` | Guarda la hora de arranque, en nanosegundos |
| `f = (time.time_ns() - t0) // 33333333` | Cuadros de 1/30 de segundo desde el arranque |
| `efecto = EFECTOS[f // 150 % 5]` | Cada 150 cuadros (5 s), el siguiente efecto |
| `tira[i] = efecto(i, f)` | El color de cada LED |
| `tira.write()` | Manda los 60 colores juntos a la tira |

## 5. Habla con la tira en vivo (REPL)

Con la simulación corriendo, haz clic en la consola y pulsa `Ctrl+C`. Aparece `>>>`. Escribe, una por línea:

```text
tira.fill(fuego(0, 0))
tira.write()
```

Para prender solo el primer LED en rojo:

```text
tira[0] = (255, 0, 0)
tira.write()
```

## 6. Los colores del video, en tu computadora

Desde la carpeta de la guía, con Python 3.10 o más reciente:

```text
python simular.py --comprobar
python simular.py --cuadros 750 --salida colores-30.json
```

## 7. Pruébalo

- Cambia `EFECTOS[f // 150 % 5]` por `meteorito`: solo el meteorito, para siempre.
- Cambia `f // 3` por `f // 2` en la persecución: corre más rápido.
- Cambia `(b // 4, b // 3, b)` por `(b, 0, b // 2)`: la respiración se vuelve rosa.
- ¿Cuál efecto pondrías en tu cuarto? Cuéntanos en los comentarios del video.

---
Guía: CC BY-SA 4.0 · Código: MIT
