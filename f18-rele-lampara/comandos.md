# Un foco que prende con un relé · paso a paso

Guía del video. Aquí no hay comandos de terminal: todo se hace en Wokwi, en el navegador. Lo que se copia y pega tal
cual son dos archivos: [`main.py`](main.py) y [`diagram.json`](diagram.json).

**Corriente de casa: solo con supervisión y protección; aquí es simulación.** El foco de este circuito es un LED.

## 1. Los pasos en Wokwi

1. wokwi.com/projects/new/micropython-esp32
2. Pega main.py y diagram.json
3. Botón verde y clic en «aplauso»

Wokwi no trae micrófono entre sus piezas: el botón **aplauso** hace sus veces.

## 2. El reto

Antes de presionar: el ESP32 da 3.3 V. ¿Cómo prende un foco de casa? Anota tu respuesta y luego mira el relé.

## 3. El programa, línea por línea

| Línea | Qué hace |
|---|---|
| `from machine import Pin` | Trae los pines |
| `import time` | Trae las funciones para esperar |
| `boton = Pin(4, Pin.IN, Pin.PULL_UP)` | El pin 4 lee el botón; la resistencia interna lo deja en 1 |
| `rele = Pin(26, Pin.OUT, value=0)` | El pin 26 va a `IN` del relé: salida, empieza en 0 |
| `prendido = False` | El foco empieza apagado |
| `antes = 1` | La última lectura del botón (suelto) |
| `print("foco: apagado")` | Escribe el estado inicial en la consola |
| `while True:` | Repite para siempre |
| `ahora = boton.value()` | Lee el botón: 1 suelto, 0 presionado |
| `if antes == 1 and ahora == 0:` | Solo en el momento en que lo presionas |
| `prendido = not prendido` | Cambia el estado del foco |
| `rele.value(prendido)` | Pone el pin 26 en 1 o en 0: el relé cambia |
| `print("foco:", "prendido" if prendido else "apagado")` | Escribe el estado nuevo |
| `time.sleep_ms(200)` | Espera 200 ms para no contar dos veces la misma pulsación |
| `antes = ahora` | Guarda la lectura para la siguiente vuelta |
| `time.sleep_ms(10)` | Espera 10 ms entre lecturas |

## 4. Habla con el relé en vivo (REPL)

Con la simulación corriendo, haz clic en la consola y pulsa `Ctrl+C`. Aparece `>>>`. Escribe, una por línea:

```text
rele.on()
rele.off()
```

El relé cambia y el foco se prende y se apaga.

## 5. Pruébalo

- Al revés: pasa el foco de `NO` a `NC` en `diagram.json`.
- Una espera más larga: `time.sleep_ms(1000)`.
- ¿Qué aparato de tu casa automatizarías primero? Cuéntanos en los comentarios del video.

---
Guía: CC BY-SA 4.0 · Código: MIT
