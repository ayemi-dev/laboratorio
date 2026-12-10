# Un sensor de estacionamiento · paso a paso

Guía del video. Aquí no hay comandos de terminal: todo se hace en Wokwi, en el navegador. Lo que se copia y pega tal
cual son dos archivos: [`main.py`](main.py) y [`diagram.json`](diagram.json).

## 1. Los pasos en Wokwi

1. wokwi.com/projects/new/micropython-esp32
2. Pega main.py y diagram.json
3. Botón verde y acerca el objeto

Para acercar el objeto: con la simulación corriendo, clic sobre el sensor y mueve la barra deslizante (de 2 a 400 cm).

## 2. El reto

Antes de moverla: ¿a cuántos centímetros se prende el rojo? Anota tu respuesta y luego pruébalo.

## 3. El programa, línea por línea

| Línea | Qué hace |
|---|---|
| `from machine import Pin, time_pulse_us` | Trae los pines y la función que mide pulsos |
| `import time` | Trae las funciones para esperar |
| `disparo = Pin(5, Pin.OUT, value=0)` | El pin 5 va a `TRIG`: salida, empieza en 0 |
| `eco = Pin(18, Pin.IN)` | El pin 18 lee `ECHO` |
| `rojo = Pin(26, Pin.OUT, value=0)` | El LED rojo en el pin 26, apagado al empezar |
| `antes = -1` | La última distancia escrita (ninguna todavía) |
| `while True:` | Repite para siempre |
| `disparo.on()` · `time.sleep_us(10)` · `disparo.off()` | `TRIG` en alto 10 microsegundos: empieza una medición |
| `pulso = time_pulse_us(eco, 1, 30_000)` | Cuánto dura en alto el pulso de `ECHO`, en microsegundos (negativo si no llega) |
| `if pulso > 0:` | Solo sigue si hubo eco |
| `cm = pulso // 58` | Lo pasa a centímetros: 58 µs por centímetro |
| `rojo.value(cm < 20)` | Prende el rojo si está a menos de 20 cm; si no, lo apaga |
| `if cm != antes:` … `antes = cm` | Escribe la distancia en la consola solo cuando cambia |
| `time.sleep_ms(100)` | Espera 100 milisegundos |

## 4. Habla con el LED en vivo (REPL)

Con la simulación corriendo, haz clic en la consola y pulsa `Ctrl+C`. Aparece `>>>`. Escribe, una por línea:

```text
rojo.on()
rojo.off()
```

El LED se prende y se apaga.

## 5. Pruébalo

- Otro límite: `rojo.value(cm < 50)`.
- Al revés: `rojo.value(cm >= 20)`.
- ¿Dónde usarías un sensor de distancia? Cuéntanos en los comentarios del video.

---
Guía: CC BY-SA 4.0 · Código: MIT
