# Una luz de noche con fotorresistencia · paso a paso

Guía del video. Aquí no hay comandos de terminal: todo se hace en Wokwi, en el navegador. Lo que se copia y pega tal
cual son dos archivos: [`main.py`](main.py) y [`diagram.json`](diagram.json).

## 1. Los pasos en Wokwi

1. wokwi.com/projects/new/micropython-esp32
2. Pega main.py y diagram.json
3. Botón verde
4. Clic en la fotorresistencia y baja la luz

## 2. El reto

Antes de abrir `main.py`: baja la luz y el LED se prende solo. ¿A cuántos lux crees que se prende? Anota tu respuesta
y luego busca `UMBRAL` en el código.

## 3. El programa, línea por línea

| Línea | Qué hace |
|---|---|
| `from machine import ADC, Pin` | Trae el convertidor analógico y los pines |
| `import time` | Trae las funciones para esperar |
| `UMBRAL = 50  # lux` | Con menos de 50 lux, el LED se prende |
| `RL10 = 50_000  # ohms con 10 lux` | Un dato de la fotorresistencia de Wokwi (atributo `rl10`) |
| `GAMMA = 0.7` | Otro dato de la fotorresistencia de Wokwi (atributo `gamma`) |
| `sensor = ADC(Pin(34), atten=ADC.ATTN_11DB)` | Lee el voltaje del pin 34 |
| `led = Pin(26, Pin.OUT)` | El pin 26 manda el LED |
| `def leer_lux():` | Lee el sensor y devuelve los lux |
| `lectura = sensor.read_u16()  # de 0 a 65535` | La lectura del `ADC`, de 0 a 65535 |
| `lectura = min(max(lectura, 1), 65_534)` | Evita dividir entre cero en los extremos |
| `ohms = 10_000 * lectura / (65_535 - lectura)` | El valor de la fotorresistencia, que está en serie con 10 kΩ |
| `return (RL10 * 10 ** GAMMA / ohms) ** (1 / GAMMA)` | De ohms a lux, con la cuenta de la documentación de Wokwi |
| `while True:` | Repite para siempre |
| `oscuro = lux < UMBRAL` | `True` si hay menos luz que el umbral |
| `led.value(oscuro)` | Prende o apaga el LED |
| `print("LED", estado, round(lux), "lux")` | Avisa en la consola cuando el LED cambia |
| `time.sleep_ms(100)` | Lee diez veces por segundo |

## 4. Pregúntale al sensor en vivo (REPL)

Con la simulación corriendo, haz clic en la consola y pulsa `Ctrl+C`. Aparece `>>>`. Escribe, una por línea:

```text
sensor.read_u16()
leer_lux()
```

La primera da la lectura cruda (de 0 a 65535) y la segunda, los lux. Mueve el control de luz de la fotorresistencia y
vuelve a escribirlas: los lux deben parecerse a los del control. Para prender y apagar el LED a mano:

```text
led.value(1)
led.value(0)
```

## 5. Pruébalo

- Otro umbral: cambia el `50` de `UMBRAL = 50  # lux`.
- Más lento: `time.sleep_ms(500)` lee dos veces por segundo.
- ¿Dónde pondrías una luz que se prende sola? Cuéntanos en los comentarios del video.

---
Guía: CC BY-SA 4.0 · Código: MIT
