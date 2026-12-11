# Un arcoíris que corre en una tira de LEDs: ESP32, MicroPython y Wokwi

Una tira de 16 LEDs NeoPixel conectada a un ESP32 simulado en [Wokwi](https://wokwi.com/), con un arcoíris que avanza
sin parar. Todo el programa está en [`main.py`](main.py), en MicroPython, y usa el módulo `neopixel` que ya trae
MicroPython: un solo pin del ESP32 maneja los 16 LEDs.

Sigue a dos videos de la saga: [`f7-oled-animacion/`](../f7-oled-animacion/) animó una pantalla OLED cuadro por cuadro
y [`f13-micropython-esp32/`](../f13-micropython-esp32/) pasó el ESP32 a MicroPython con un LED. Ahora son 16 LEDs de
color.

## Ábrelo en Wokwi (en el navegador, sin cuenta)

1. Abre un proyecto nuevo de MicroPython con el ESP32: https://wokwi.com/projects/new/micropython-esp32
2. En la pestaña `main.py`, borra el ejemplo y pega [`main.py`](main.py). Wokwi lo carga y lo ejecuta solo al iniciar.
3. En la pestaña `diagram.json`, reemplaza todo por [`diagram.json`](diagram.json): el ESP32 y una tira de 16 LEDs
   (`wokwi-led-strip`) con su entrada de datos `DIN` en el pin 2.
4. Pulsa el botón verde: el arcoíris corre por la tira.

## Cómo funciona, en tres capas

**1. La tira.** `NeoPixel(Pin(2, Pin.OUT), N)` crea la tira de `N` LEDs sobre el pin 2. Cada LED se lee y se escribe
como un elemento de una lista: `tira[0]`, `tira[1]`…

**2. El color.** Cada LED recibe una tupla `(rojo, verde, azul)`, cada número de 0 a 255. La función `rueda(p)` convierte
un número de 0 a 254 en un color de la rueda: de rojo a verde, de verde a azul y de azul otra vez a rojo. Los 16 LEDs se
reparten la rueda completa (`i * 255 // N`), así que la tira entera muestra un arcoíris.

**3. El movimiento.** Cambiar `tira[i]` no prende nada todavía: `tira.write()` manda los 16 colores juntos a la tira.
Después `paso` avanza 5 lugares en la rueda y el programa espera 30 milisegundos. Como todos los colores se recorren un
paso en cada vuelta, el arcoíris corre.

## Habla con la tira en vivo (REPL)

Con la simulación corriendo, haz clic en la consola de abajo y pulsa `Ctrl+C`: `main.py` se detiene y aparece `>>>`, el
REPL de MicroPython. Escribe, una por línea:

```text
tira.fill((0, 0, 255))
tira.write()
```

Toda la tira se pone azul. Prueba otros colores con `tira[0] = (255, 0, 0)` y `tira.write()`.

## Pruébalo

- **Más rápido o más lento:** cambia el `5` de `paso = (paso + 5) % 255` o el `30` de `time.sleep_ms(30)`.
- **Otra tira:** cambia `N = 16` y el atributo `"pixels"` de la tira en `diagram.json` al mismo número.
- **Un anillo o una matriz:** Wokwi también tiene un anillo de LEDs (`wokwi-led-ring`) y una matriz
  (`wokwi-led-matrix`), descritos igual que la tira, como compatibles con WS2812 NeoPixel.

## Para tomar en cuenta

- **Versión de MicroPython:** el `env` de `diagram.json` es el de la plantilla de Wokwi. Si Wokwi muestra otro al abrir
  la plantilla, usa el suyo.
- **Con una tira física:** revisa en la hoja de datos de tu tira qué voltaje y cuánta corriente pide antes de conectarla
  al ESP32. En la simulación la tira toma la alimentación del pin `3V3`.
- ¿Qué le pondrías tú a una tira de LEDs: tu cuarto, tu escritorio o tu negocio? Cuéntanos en los comentarios del video.

Verificado el 3 de diciembre de 2026 en la documentación oficial de MicroPython y Wokwi.

## Programas y sitios

| Recurso | Enlace |
|---|---|
| Wokwi, proyecto nuevo de MicroPython con el ESP32 | https://wokwi.com/projects/new/micropython-esp32 |
| Módulo `neopixel` de MicroPython | https://docs.micropython.org/en/latest/library/neopixel.html |
| Referencia rápida de MicroPython para el ESP32 (NeoPixel) | https://docs.micropython.org/en/latest/esp32/quickref.html |
| La tira de LEDs en Wokwi | https://docs.wokwi.com/parts/wokwi-led-strip |
| Guía de MicroPython de Wokwi | https://docs.wokwi.com/guides/micropython |
| Video anterior: MicroPython en el ESP32 | [`f13-micropython-esp32/`](../f13-micropython-esp32/) |
| Video anterior: animación en la OLED | [`f7-oled-animacion/`](../f7-oled-animacion/) |

Ayemi no tiene relación con Wokwi ni con MicroPython. La documentación de MicroPython llama a estos LEDs «WS2812 /
NeoPixel», y Wokwi describe su tira como «WS2812 NeoPixel Compatible».

---
Código: MIT · Guía: CC BY-SA 4.0 · ¿Tu prototipo necesita su propia placa? Lo construimos: https://ayemi.org/enlaces
