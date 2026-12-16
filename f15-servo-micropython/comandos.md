# Un servo que sigue a la perilla · paso a paso

Guía del video. Aquí no hay comandos de terminal: todo se hace en Wokwi, en el navegador. Lo que se copia y pega tal
cual son dos archivos: [`main.py`](main.py) y [`diagram.json`](diagram.json).

## 1. Los pasos en Wokwi

1. wokwi.com/projects/new/micropython-esp32
2. Pega main.py y diagram.json
3. Botón verde y gira la perilla

Para girar la perilla: clic sobre ella y luego flechas (paso fino), `Page Up` o `Page Down` (paso grande), `Inicio` (al
principio) o `Fin` (al final).

## 2. El reto

Antes de girarla: si la dejas **a la mitad**, ¿hacia dónde apunta el servo? Anota tu respuesta y luego pruébalo.

## 3. El programa, línea por línea

| Línea | Qué hace |
|---|---|
| `from machine import Pin, ADC, PWM` | Trae los pines, el lector analógico y los pulsos |
| `import time` | Trae las funciones para esperar |
| `perilla = ADC(Pin(34), atten=ADC.ATTN_11DB)` | La perilla, leída en el pin 34 |
| `servo = PWM(Pin(18), freq=50, duty_u16=1638)` | El servo en el pin 18: 50 pulsos por segundo; 1638 de 65535 son unos 0.5 ms al empezar |
| `antes = -1` | El último ángulo escrito (ninguno todavía) |
| `while True:` | Repite para siempre |
| `lectura = perilla.read_u16()` | Lee la perilla: de 0 a 65535 |
| `angulo = lectura * 180 // 65535` | La pasa a grados: de 0 a 180 |
| `pulso = 500_000 + angulo * 2_000_000 // 180` | El largo del pulso en nanosegundos: de 0.5 a 2.5 ms |
| `servo.duty_ns(pulso)` | Manda ese pulso al servo |
| `if angulo != antes:` … `antes = angulo` | Escribe el ángulo en la consola solo cuando cambia |
| `time.sleep_ms(20)` | Espera 20 milisegundos |

## 4. Habla con el servo en vivo (REPL)

Con la simulación corriendo, haz clic en la consola y pulsa `Ctrl+C`. Aparece `>>>`. Escribe, una por línea:

```text
servo.duty_ns(1_500_000)
servo.duty_ns(500_000)
servo.duty_ns(2_500_000)
```

El servo va al centro, a un extremo y al otro.

## 5. Pruébalo

- Invierte el giro: `angulo = 180 - lectura * 180 // 65535`.
- Que la perilla completa solo lo lleve al centro: cambia el `180` de esa línea por `90`.
- ¿Qué moverías tú con un servo? Cuéntanos en los comentarios del video.

---
Guía: CC BY-SA 4.0 · Código: MIT
