# Una melodía en un buzzer · paso a paso

Guía del video. Aquí no hay comandos de terminal: todo se hace en Wokwi, en el navegador. Lo que se copia y pega tal
cual son dos archivos: [`main.py`](main.py) y [`diagram.json`](diagram.json).

## 1. Los pasos en Wokwi

1. wokwi.com/projects/new/micropython-esp32
2. Pega main.py y diagram.json
3. Sube el volumen y pulsa el botón verde

## 2. El reto

Antes de leer el código: escucha las primeras notas. ¿Adivinas qué canción es?

## 3. El programa, línea por línea

| Línea | Qué hace |
|---|---|
| `from machine import Pin, PWM` | Trae los pines y el PWM |
| `import time` | Trae las funciones para esperar |
| `NOTAS = {` … `}` | La frecuencia de cada nota, en hercios |
| `MELODIA = [` … `]` | La melodía: pares de nota y tiempos |
| `PULSO = 180` | Un tiempo dura 180 milisegundos |
| `buzzer = PWM(Pin(25), freq=440, duty_u16=0)` | El pin 25 como salida PWM, en silencio |
| `while True:` | Repite para siempre |
| `for nota, tiempos in MELODIA:` | Recorre la melodía, nota por nota |
| `buzzer.freq(NOTAS[nota])` | Pone la frecuencia de la nota |
| `buzzer.duty_u16(32768)` | La hace sonar: la mitad del ciclo en alto |
| `print(nota, NOTAS[nota])` | Escribe la nota y su frecuencia en la consola |
| `time.sleep_ms(tiempos * PULSO - 20)` | Sostiene la nota lo que dura |
| `buzzer.duty_u16(0)` | Calla el buzzer |
| `time.sleep_ms(20)` | Un silencio corto entre notas |
| `print("fin")` | Avisa que terminó la melodía |
| `time.sleep_ms(3000)` | Espera 3 segundos y vuelve a empezar |

## 4. Habla con el buzzer en vivo (REPL)

Con la simulación corriendo, haz clic en la consola y pulsa `Ctrl+C`. Aparece `>>>`. Escribe, una por línea:

```text
buzzer.freq(440)
buzzer.duty_u16(32768)
buzzer.duty_u16(0)
```

La segunda línea hace sonar un la de 440 Hz; la tercera lo calla.

## 5. Pruébalo

- Más rápido: `PULSO = 120`.
- Una octava más aguda: duplica las frecuencias de `NOTAS`.
- ¿Qué canción quieres que toque el siguiente? Cuéntanos en los comentarios del video.

---
Guía: CC BY-SA 4.0 · Código: MIT
