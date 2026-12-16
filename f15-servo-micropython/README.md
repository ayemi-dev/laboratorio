# Un servo que sigue a la perilla: ESP32, MicroPython y Wokwi

Un servo pequeño y una perilla (un potenciómetro) conectados a un ESP32 simulado en [Wokwi](https://wokwi.com/). Giras
la perilla y el servo la sigue. Todo el programa está en [`main.py`](main.py), en MicroPython: el ESP32 lee la perilla
con su convertidor analógico (`ADC`) y mueve el servo con pulsos (`PWM`).

Sigue a dos videos de la saga: [`f13-micropython-esp32/`](../f13-micropython-esp32/) pasó el ESP32 a MicroPython con
un LED y [`f14-neopixel-arcoiris/`](../f14-neopixel-arcoiris/) prendió una tira de 16 LEDs. Ahora algo se mueve.

**El reto del video:** si giras la perilla a la mitad, ¿hacia dónde apunta el servo? Pruébalo antes de leer la
respuesta, al final de «Cómo funciona».

## Ábrelo en Wokwi (en el navegador, sin cuenta)

1. Abre un proyecto nuevo de MicroPython con el ESP32: https://wokwi.com/projects/new/micropython-esp32
2. En la pestaña `main.py`, borra el ejemplo y pega [`main.py`](main.py). Wokwi lo carga y lo ejecuta solo al iniciar.
3. En la pestaña `diagram.json`, reemplaza todo por [`diagram.json`](diagram.json): el ESP32, una perilla
   (`wokwi-potentiometer`) con su salida `SIG` en el pin 34 y un servo (`wokwi-servo`) con su señal `PWM` en el pin 18.
4. Pulsa el botón verde y gira la perilla: el servo la sigue y la consola escribe el ángulo.

**Cómo girar la perilla:** haz clic sobre ella y usa el teclado: flechas izquierda y derecha para pasos finos, Re Pág y
Av Pág (`Page Up` y `Page Down`) para pasos grandes, `Inicio` para llevarla al principio y `Fin` al final.

## Cómo funciona, en tres pasos

**1. Leer la perilla.** `ADC(Pin(34), atten=ADC.ATTN_11DB)` prepara el pin 34 para leer voltajes. `read_u16()` da un
número de 0 a 65535: 0 con la perilla al principio y 65535 al final.

**2. Pasarla a grados.** `lectura * 180 // 65535` convierte ese número en un ángulo de 0 a 180 grados, sin decimales.

**3. Mover el servo.** `PWM(Pin(18), freq=50, ...)` manda un pulso 50 veces por segundo por el pin 18. Lo que cambia es
lo que dura cada pulso: al crearlo, `duty_u16=1638` (1638 de 65535, unos 0.5 ms); luego `duty_ns` lo fija en
nanosegundos. Este programa usa de 0.5 ms (500 000 ns) para 0 grados a
2.5 ms (2 500 000 ns) para 180. El programa solo escribe en la consola cuando el ángulo cambia.

**La respuesta del reto:** a la mitad, el ángulo es 90 y el pulso dura 1.5 ms. En la simulación, el servo apunta **al
centro**.

## Pruébalo

- **Al revés:** cambia `angulo = lectura * 180 // 65535` por `angulo = 180 - lectura * 180 // 65535` y gira otra vez.
- **Medio recorrido:** cambia el `180` de esa línea por `90`: la perilla completa mueve el servo solo hasta el centro.
- **Otra perilla:** Wokwi también tiene una perilla deslizable (`wokwi-slide-potentiometer`).
- **Habla con el servo en vivo (REPL):** haz clic en la consola y pulsa `Ctrl+C`. Aparece `>>>`. Escribe
  `servo.duty_ns(1_500_000)` y el servo va al centro.

## Para tomar en cuenta

- **Versión de MicroPython:** el `env` de `diagram.json` es el de la plantilla de Wokwi. Si Wokwi muestra otro al abrir
  la plantilla, usa el suyo.
- **Con una placa real:** según la documentación de MicroPython, con `ADC.ATTN_11DB` el ESP32 mide de 150 mV a 2450 mV,
  así que con la perilla a 3.3 V la lectura llega a su tope antes del final del giro, y la mitad del giro puede no dar
  90 grados exactos. Wokwi tampoco simula la parte analógica completa. Los pulsos que acepta cada servo varían: revisa
  la hoja de datos del tuyo y aliméntalo con la fuente que pida (Wokwi marca su pin `V+` como 5 V).
- ¿Qué moverías tú con un servo? Cuéntanos en los comentarios del video.

Verificado el 9 de diciembre de 2026 en la documentación oficial de MicroPython y Wokwi.

## Programas y sitios

| Recurso | Enlace |
|---|---|
| Wokwi, proyecto nuevo de MicroPython con el ESP32 | https://wokwi.com/projects/new/micropython-esp32 |
| Referencia rápida de MicroPython para el ESP32 (PWM y ADC) | https://docs.micropython.org/en/latest/esp32/quickref.html |
| Clase `PWM` de MicroPython | https://docs.micropython.org/en/latest/library/machine.PWM.html |
| Clase `ADC` de MicroPython | https://docs.micropython.org/en/latest/library/machine.ADC.html |
| El servo en Wokwi | https://docs.wokwi.com/parts/wokwi-servo |
| La perilla en Wokwi | https://docs.wokwi.com/parts/wokwi-potentiometer |
| Video anterior: MicroPython en el ESP32 | [`f13-micropython-esp32/`](../f13-micropython-esp32/) |
| Video anterior: tira de LEDs | [`f14-neopixel-arcoiris/`](../f14-neopixel-arcoiris/) |

Ayemi no tiene relación con Wokwi ni con MicroPython.

---
Código: MIT · Guía: CC BY-SA 4.0 · ¿Tu prototipo necesita su propia placa? Lo construimos: https://ayemi.org/enlaces
