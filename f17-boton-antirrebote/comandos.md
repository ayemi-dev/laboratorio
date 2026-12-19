# Antirrebote con MicroPython · paso a paso

Guía del video. Aquí no hay comandos de terminal: todo se hace en Wokwi, en el navegador. Lo que se copia y pega tal
cual son dos archivos: [`main.py`](main.py) y [`diagram.json`](diagram.json).

## 1. Los pasos en Wokwi

1. wokwi.com/projects/new/micropython-esp32
2. Pega main.py y diagram.json
3. Botón verde y presiona el botón rojo

## 2. El reto

Antes de presionarlo: si lo presionas UNA vez, ¿cuánto marca cada pantalla? Anota tu respuesta y luego pruébalo.

## 3. El programa, línea por línea

| Línea | Qué hace |
|---|---|
| `from machine import Pin` | Trae los pines |
| `import time` | Trae el reloj en milisegundos |
| `DIGITOS = (...)` | Máscaras de segmentos del 0 al 9 |
| `def pantalla(clk, dio):` | Configura la comunicación con el TM1637 |
| `def enviar(pantalla, datos):` | Escribe los bytes en el módulo |
| `sin_filtro = pantalla(13, 14)` | Pantalla izquierda |
| `con_filtro = pantalla(23, 22)` | Pantalla derecha |
| `boton = Pin(4, Pin.IN, Pin.PULL_UP)` | El botón en el pin 4: 1 suelto, 0 presionado |
| `def mostrar(segmentos, n):` | Escribe la cifra completa (0 a 9999) |
| `def al_bajar(pin):` … `crudas += 1` | Suma uno a la cuenta sin filtro |
| `boton.irq(al_bajar, Pin.IRQ_FALLING)` | Llama a `al_bajar` cada vez que el pin baja de 1 a 0 |
| `ahora = time.ticks_ms()` | El momento actual, en milisegundos |
| `if valor != lectura:` … `lectura, cambio = valor, ahora` | Si el botón cambió, guarda cuándo |
| `quieto = time.ticks_diff(ahora, cambio)` | Cuántos milisegundos lleva sin cambiar |
| `if lectura != estable and quieto > 50:` | Acepta el valor nuevo solo si lleva más de 50 ms quieto |
| `if estable == 0:` … `limpias += 1` | Si el valor aceptado es «presionado», suma uno a la cuenta con filtro |
| `print("sin filtro:", cuentas[0], "| con filtro:", cuentas[1])` | Escribe las dos cuentas cuando cambian |
| `time.sleep_ms(1)` | Espera 1 milisegundo y repite |

## 4. Habla con las pantallas en vivo (REPL)

Con la simulación corriendo, haz clic en la consola y pulsa `Ctrl+C`. Aparece `>>>`. Escribe, una por línea:

```text
mostrar(sin_filtro, 8)
mostrar(con_filtro, 7)
```

La pantalla de la izquierda muestra 8 y la de la derecha, 7.

## 5. Pruébalo

- Sin rebote: agrega `"bounce": "0"` a los `attrs` del botón en `diagram.json`.
- Otra espera: `if lectura != estable and quieto > 5:`
- ¿Qué botón de tu casa crees que tiene antirrebote? Cuéntanos en los comentarios del video.

---
Guía: CC BY-SA 4.0 · Código: MIT
