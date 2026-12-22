# Un semáforo, pieza por pieza · paso a paso

Guía del video. La placa se prueba en Wokwi, en el navegador: lo que se copia y pega tal cual son dos archivos,
[`main.py`](main.py) y [`diagram.json`](diagram.json).

## 1. Los pasos en Wokwi

1. Abre https://wokwi.com/projects/new/micropython-esp32
2. Pega `main.py` en su pestaña y `diagram.json` en la suya
3. Botón verde: verde 3 s, amarillo 1 s, rojo 3 s, y otra vez

## 2. El armado (protoboard real)

| Cable o pieza | De | A |
|---|---|---|
| Cable rojo | Pin 25 | `a7` |
| Cable amarillo | Pin 26 | `a12` |
| Cable verde | Pin 27 | `a17` |
| Resistencias de 220 Ω | `e7`, `e12`, `e17` | `f7`, `f12`, `f17` |
| LEDs (ánodo +) | `j7` rojo, `j12` amarillo, `j17` verde | — |
| LEDs (cátodo −) | — | Riel azul (−) |
| Cable negro | Riel azul (−) | GND |

## 3. El código

| Renglón | Qué hace |
|---|---|
| `from machine import Pin` | Trae `Pin`, la clase que maneja los pines |
| `import time` | Trae el reloj |
| `rojo = Pin(25, Pin.OUT)` | El LED rojo, en el pin 25, como salida |
| `def luz(r, a, v, segundos):` | Pone las tres luces (1 prendida, 0 apagada) y espera |
| `time.sleep(segundos)` | Espera esos segundos |
| `while True:` | Repite para siempre |
| `luz(0, 0, 1, 3)  # verde` | Solo verde, 3 segundos |

## 4. Habla con el semáforo en vivo (REPL)

Con la simulación corriendo, haz clic en la consola de abajo y pulsa `Ctrl+C`: `main.py` se detiene y aparece `>>>`.
Escribe, una por línea:

```text
luz(1, 1, 1, 0)
luz(0, 0, 0, 0)
```

La primera prende las tres luces; la segunda las apaga. Para prender solo el amarillo:

```text
amarillo.value(1)
```

## 5. La luz del video, en tu computadora

Desde la carpeta de la guía, con Python 3.10 o más reciente:

```text
python simular.py --comprobar
python simular.py --segundos 21 --salida tiempos.json
```

## 6. Pruébalo

- Cambia el `3` del verde por `5`: el verde dura 5 segundos.
- Agrega un renglón `luz(1, 1, 0, 1)  # rojo y amarillo` después del rojo: un aviso antes del verde.
- Haz que el amarillo parpadee: cambia `luz(0, 1, 0, 1)` por seis renglones que alternen `luz(0, 1, 0, 1)` y
  `luz(0, 0, 0, 1)` (prendido y apagado, un segundo cada uno).
- ¿Qué le agregarías? Cuéntanos en los comentarios del video.

---
Guía: CC BY-SA 4.0 · Código: MIT
