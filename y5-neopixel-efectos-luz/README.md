# Cinco efectos de luz para tu tira LED: arcoíris, persecución, respiración, fuego y meteorito

Una tira de 60 LEDs NeoPixel conectada a un ESP32 que pasa por **cinco efectos**, 5 segundos cada uno, sin parar. Todo
el programa está en [`main.py`](main.py), en MicroPython, con el módulo `neopixel` que ya trae MicroPython. Un solo pin
del ESP32 maneja los 60 LEDs.

Cada efecto es una función de **tres renglones**: recibe el número de LED (`i`) y el cuadro (`f`, 30 por segundo) y
devuelve un color `(rojo, verde, azul)`. En el video, la luz de cada LED se dibujó con estas mismas funciones:
[`simular.py`](simular.py) ejecuta este `main.py` en tu computadora y guarda lo que el programa le manda a la tira en
cada cuadro.

Es la continuación de [`x4-neopixel-3d/`](../x4-neopixel-3d/) (un arcoíris en 30 LEDs) y de
[`f14-neopixel-arcoiris/`](../f14-neopixel-arcoiris/).

## Ábrelo en Wokwi (en el navegador, sin cuenta)

1. Abre un proyecto nuevo de MicroPython con el ESP32: https://wokwi.com/projects/new/micropython-esp32
2. En la pestaña `main.py`, borra el ejemplo y pega [`main.py`](main.py). Wokwi lo carga y lo ejecuta solo al iniciar.
3. En la pestaña `diagram.json`, reemplaza todo por [`diagram.json`](diagram.json): el ESP32 y una tira de 60 LEDs
   (`wokwi-led-strip`, atributo `"pixels": "60"`) con su entrada de datos `DIN` en el pin 2.
4. Pulsa el botón verde: cada 5 segundos cambia el efecto.

## Los cinco efectos

| Efecto | Los tres renglones | Qué hace |
|---|---|---|
| Arcoíris | `def arcoiris(i, f):`<br>`x = i * 768 // N + f * 12`<br>`return rueda(x)` | Reparte la rueda de colores (768 pasos) a lo largo de los 60 LEDs y la gira 12 pasos por cuadro: da una vuelta en 64 cuadros, unos 2 segundos |
| Persecución | `def persecucion(i, f):`<br>`b = (i - f // 3) % 4 == 0`<br>`return (0, 190 * b, 255 * b)` | Prende uno de cada cuatro LEDs en azul cian; cada 3 cuadros el patrón avanza un lugar |
| Respiración | `def respiracion(i, f):`<br>`b = abs(f * 6 % 510 - 255)`<br>`return (b // 4, b // 3, b)` | Toda la tira sube y baja de brillo en triángulo, de 0 a 255 y de vuelta, en 85 cuadros (casi 3 segundos) |
| Fuego | `def fuego(i, f):`<br>`a = azar(i + f // 3 * N) \| 96`<br>`return (a, a * a // 400, 0)` | Cada LED toma un brillo distinto cada 3 cuadros, entre rojo oscuro y naranja |
| Meteorito | `def meteorito(i, f):`<br>`k = max(0, 15 - (f - i) % 80)`<br>`return (k * 17, k * k, k * 17)` | Una cabeza casi blanca avanza un LED por cuadro con una cola de 14 LEDs que se apaga en morado; sale otro cada 80 cuadros |

## Cómo funciona

**La tira.** `neopixel.NeoPixel(Pin(2, Pin.OUT), N)` crea la tira de `N = 60` LEDs sobre el pin 2. Cada LED se escribe
como un elemento de una lista, con una tupla `(rojo, verde, azul)`, y nada prende hasta `tira.write()`, que manda los 60
colores juntos.

**El reloj.** `f = (time.time_ns() - t0) // 33333333` cuenta cuadros de 1/30 de segundo desde que arrancó el programa.
Los efectos dependen de `f`, no de cuántas vueltas da el ciclo: si la placa tarda más en una vuelta, el efecto no se
atrasa, se salta cuadros.

**El cambio de efecto.** `EFECTOS[f // 150 % 5]`: cada 150 cuadros (5 segundos) toca el siguiente de la lista, y después
del quinto vuelve el primero.

**La rueda de colores.** `rueda(x)` convierte un número de 0 a 767 en un color: del rojo al verde, del verde al azul y del
azul de vuelta al rojo. Los dos canales que cambian siempre suman 255, así que el brillo es parejo.

**El azar que no es azar.** `azar(n)` multiplica `n` por un número grande, se queda con 32 bits y toma los 8 de arriba:
un valor de 0 a 255 que parece al azar, pero el mismo `n` siempre da el mismo resultado. Por eso el fuego del video es
exactamente el que hace tu placa. El `| 96` evita que un LED se apague del todo: el fuego brinca entre brasas oscuras y
llamas brillantes.

## Los colores del video (en tu computadora)

[`simular.py`](simular.py) carga `main.py` tal cual, con tres módulos de mentira (`machine`, `neopixel` y `time`): el
reloj de mentira avanza exactamente un cuadro en cada `tira.write()` y el script guarda los 60 colores. Necesita Python
3.10 o más reciente. Desde esta carpeta:

```text
python simular.py --comprobar
python simular.py --cuadros 750 --salida colores-30.json
```

`--comprobar` revisa que los valores van de 0 a 255, que cada ventana de 150 cuadros es el efecto que toca y que el
meteorito se repite cada 80 cuadros. `colores-30.json` trae los 750 cuadros de los cinco efectos (25 segundos).

## Habla con la tira en vivo (REPL)

Con la simulación corriendo, haz clic en la consola de abajo y pulsa `Ctrl+C`: `main.py` se detiene y aparece `>>>`.
Escribe, una por línea:

```text
tira.fill(fuego(0, 0))
tira.write()
```

Toda la tira toma el color del primer LED del fuego en el cuadro 0.

## Pruébalo

- **Solo tu efecto favorito:** cambia `EFECTOS[f // 150 % 5]` por `meteorito` (o el que quieras).
- **Más rápido o más lento:** en la persecución, cambia `f // 3` por `f // 2` (más rápido) o `f // 6` (más lento).
- **Otro color de respiración:** cambia `(b // 4, b // 3, b)` por `(b, 0, b // 2)`: respira en rosa.
- **Otra tira:** cambia `N = 60` y el atributo `"pixels"` de `diagram.json` al mismo número.

## Para tomar en cuenta

- **Versión de MicroPython:** el `env` de `diagram.json` es el de la plantilla de Wokwi. Si Wokwi muestra otro al abrir
  la plantilla, usa el suyo.
- **Con una tira física:** revisa en la hoja de datos de tu tira qué voltaje y cuánta corriente pide antes de conectarla
  al ESP32. En la simulación la tira toma la alimentación del pin `3V3`.
- ¿Cuál efecto pondrías en tu cuarto? Cuéntanos en los comentarios del video.

Verificado el 21 de diciembre de 2026 en la documentación oficial de MicroPython (actualizada el 16 de diciembre de
2026) y de Wokwi.
