# Una melodía en un buzzer: ESP32 y MicroPython en Wokwi

Un ESP32 simulado en [Wokwi](https://wokwi.com/) toca el comienzo de «Para Elisa», de Beethoven (1810, dominio
público), en un buzzer pasivo. Cada nota es una frecuencia: el PWM la cambia y una espera le da su duración. Todo el
programa está en [`main.py`](main.py), en MicroPython.

Sigue a la saga de MicroPython en el ESP32: [`f13-micropython-esp32/`](../f13-micropython-esp32/) prendió un LED,
[`f14-neopixel-arcoiris/`](../f14-neopixel-arcoiris/) una tira de LEDs, [`f15-servo-micropython/`](../f15-servo-micropython/)
movió un servo y [`f16-distancia-ultrasonico/`](../f16-distancia-ultrasonico/) midió distancias. Ahora el ESP32 suena.

**El reto del video:** ¿adivinas qué canción es? Si quieres jugar, escucha antes de leer el comentario de la primera
línea de `main.py`.

## Ábrelo en Wokwi (en el navegador, sin cuenta)

1. Abre un proyecto nuevo de MicroPython con el ESP32: https://wokwi.com/projects/new/micropython-esp32
2. En la pestaña `main.py`, borra el ejemplo y pega [`main.py`](main.py). Wokwi lo carga y lo ejecuta solo al iniciar.
3. En la pestaña `diagram.json`, reemplaza todo por [`diagram.json`](diagram.json): el ESP32 y un buzzer
   (`wokwi-buzzer`) con su pin positivo en el pin 25 y el negativo a tierra.
4. Sube el volumen de tu computadora y pulsa el botón verde de Wokwi. La consola escribe cada nota con su frecuencia
   (`mi5 659`, `re#5 622`…) y, al terminar, `fin`. Tres segundos después, vuelve a empezar.

## Cómo funciona, en tres pasos

**1. Una tabla de notas.** `NOTAS` guarda la frecuencia de cada nota en hercios: `"la4": 440`, `"mi5": 659`… Son
valores del temperamento igual con el la en 440 Hz, redondeados a entero.

**2. Una lista con la melodía.** `MELODIA` es una lista de pares: la nota y cuántos tiempos dura. Un tiempo es
`PULSO = 180` milisegundos; el `la4` del final dura 3 tiempos.

**3. El PWM hace sonar cada nota.** `PWM(Pin(25), freq=440, duty_u16=0)` crea la salida en silencio. Para cada nota,
`buzzer.freq(NOTAS[nota])` pone su frecuencia, `buzzer.duty_u16(32768)` la hace sonar (la mitad del ciclo en alto) y
`time.sleep_ms(tiempos * PULSO - 20)` la sostiene. Luego `buzzer.duty_u16(0)` la calla 20 ms para que dos notas iguales
seguidas no se peguen.

**La respuesta del reto:** «Para Elisa», de Beethoven. Es de 1810 y se publicó en 1867: es de dominio público.

## Pruébalo

- **Más rápido o más lento:** cambia `PULSO = 180` por `PULSO = 120` o por `PULSO = 250`.
- **Otra octava:** duplica todas las frecuencias de `NOTAS` (`"la4": 880`…) y escucha la misma melodía más aguda.
- **Más bajo:** el atributo `"volume"` del buzzer en `diagram.json` va de `"0.01"` a `"1.0"`; aquí está en `"0.3"`.
- **Tu canción:** cambia la lista `MELODIA` por otra melodía de dominio público y suma a `NOTAS` las notas que falten.

## Para tomar en cuenta

- **Por qué PWM:** el buzzer suena a la frecuencia de la señal que le llega al pin, y el PWM del ESP32 fija esa
  frecuencia. La documentación de Wokwi lo dice en su tabla del ESP32: el PWM (LEDC) está simulado y lo usan, entre
  otros, los buzzers.
- **El modo del buzzer de Wokwi:** por omisión es `"smooth"`, que según la documentación de Wokwi suena mejor con tonos
  simples de una sola frecuencia, como estas notas.
- **El ritmo no es exacto al milisegundo:** `time.sleep_ms` espera al menos lo que le pides y, según la documentación de
  MicroPython, puede tardar más si hay otro trabajo, como escribir en la consola.
- **Versión de MicroPython:** el `env` de `diagram.json` es el de la plantilla de Wokwi. Si Wokwi muestra otro al abrir
  la plantilla, usa el suyo.
- ¿Qué canción quieres que toque el siguiente? Cuéntanos en los comentarios del video.

Verificado el 19 de diciembre de 2026 en la documentación oficial de MicroPython y Wokwi, y en IMSLP.

## Programas y sitios

| Recurso | Enlace |
|---|---|
| Wokwi, proyecto nuevo de MicroPython con el ESP32 | https://wokwi.com/projects/new/micropython-esp32 |
| El buzzer en Wokwi | https://docs.wokwi.com/parts/wokwi-buzzer |
| Clase `PWM` de MicroPython | https://docs.micropython.org/en/latest/library/machine.PWM.html |
| PWM en la referencia rápida del ESP32 | https://docs.micropython.org/en/latest/esp32/quickref.html |
| «Para Elisa», partituras de dominio público (IMSLP) | https://imslp.org/wiki/F%C3%BCr_Elise,_WoO_59_(Beethoven,_Ludwig_van) |
| Video anterior: un sensor de estacionamiento | [`f16-distancia-ultrasonico/`](../f16-distancia-ultrasonico/) |

Ayemi no tiene relación con Wokwi, MicroPython ni IMSLP.

---
Código: MIT · Guía: CC BY-SA 4.0 · ¿Tu prototipo necesita su propia placa? Lo construimos: https://ayemi.org/enlaces
