# Una matriz LED 8x8 con MAX7219 · paso a paso

Guía del video. Aquí no hay comandos de terminal: todo se hace en Wokwi, en el navegador. Lo que se copia y pega tal
cual son tres archivos: [`main.py`](main.py), [`diagram.json`](diagram.json) y [`max7219.py`](max7219.py).

## 1. Los pasos en Wokwi

1. wokwi.com/projects/new/micropython-esp32
2. Pega main.py y diagram.json
3. Archivo nuevo max7219.py y pégalo
4. Botón verde

## 2. El reto

Antes de abrir `diagram.json`: son 64 LEDs. ¿Cuántos cables crees que usa? Anota tu respuesta y luego cuéntalos.

## 3. El programa, línea por línea

| Línea | Qué hace |
|---|---|
| `from machine import Pin, SPI` | Trae los pines y el bus SPI |
| `import max7219` | Trae el controlador de la matriz (el archivo `max7219.py`) |
| `import time` | Trae las funciones para esperar |
| `spi = SPI(2, 10_000_000, polarity=1, phase=0,` … `sck=Pin(18), mosi=Pin(23))` | Abre el bus SPI 2 a 10 MHz: reloj en el pin 18, datos en el 23 |
| `cs = Pin(5, Pin.OUT)` | El pin 5 elige el chip (`CS`) |
| `matriz = max7219.Matrix8x8(spi, cs, 1)` | Una pantalla de 8 × 8 con una sola matriz |
| `GRANDE = (` … `)` y `CHICO = (` … `)` | Los dos corazones: 8 renglones de 8 ceros y unos |
| `def dibujar(figura):` | Borra, prende un punto por cada `1` y lo manda con `matriz.show()` |
| `while True:` | Repite para siempre |
| `print("latido")` | Avisa en la consola que empieza el corazón |
| `for _ in range(6):` | Seis latidos: grande 300 ms, chico 300 ms |
| `print("AYEMI")` | Avisa que empieza el texto |
| `for x in range(8, -41, -1):` | La columna donde empieza el texto, de 8 a -40 |
| `matriz.text("AYEMI", x, 0, 1)` | Dibuja AYEMI desde la columna `x` |
| `time.sleep_ms(70)` | Un punto a la izquierda cada 70 ms |

## 4. Habla con la matriz en vivo (REPL)

Con la simulación corriendo, haz clic en la consola y pulsa `Ctrl+C`. Aparece `>>>`. Escribe, una por línea:

```text
matriz.fill(0)
matriz.text("A", 0, 0, 1)
matriz.show()
```

La matriz muestra una «A». Para borrarla:

```text
matriz.fill(0)
matriz.show()
```

## 5. Pruébalo

- Tu dibujo: cambia los ceros y unos de `GRANDE`.
- Más rápido: `time.sleep_ms(40)` en el texto.
- Más tenue: `matriz.brightness(2)`.
- ¿Qué dibujarías tú en 8x8? Cuéntanos en los comentarios del video.

---
Guía: CC BY-SA 4.0 · Código: MIT (`max7219.py`: micropython-max7219, MIT; aviso en `LICENCIA-max7219.txt`)
