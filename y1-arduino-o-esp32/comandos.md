# Comandos · Pregúntale al ESP32 qué trae, sin placa

Todo pasa en **Wokwi**, en el navegador y gratis. No instalas nada. Lo que se escribe va en la consola de MicroPython
del ESP32 simulado: una línea a la vez, tal cual.

## 1. Abre el ESP32 simulado

1. Abre `https://wokwi.com/projects/new/micropython-esp32`
2. Dale al **botón verde** (iniciar la simulación).
3. Haz clic en la **consola** (el panel de abajo) y pulsa `Ctrl+C`. Aparece `>>>`: ya puedes escribirle al ESP32.

## 2. ¿En qué hardware corro?

```text
import os
os.uname()
```

`os.uname()` responde con cinco datos. Mira el último, `machine`: según MicroPython, es «an identifier for the
underlying hardware (eg board, CPU)». Ahí debe decir **ESP32**.

## 3. ¿A qué velocidad va el procesador?

```text
import machine
machine.freq()
```

`machine.freq()` da la frecuencia actual del procesador en hercios («get the current frequency of the CPU»). Divide
entre un millón para tenerla en MHz. La hoja de datos del ESP32 dice que puede llegar a **240 MHz**; el número que veas
es la frecuencia a la que lo dejó MicroPython.

## 4. ¿Ve redes wifi?

```text
import network
wlan = network.WLAN()
wlan.active(True)
wlan.scan()
```

- `network.WLAN()` crea la interfaz de estación (la que se conecta a una red).
- `wlan.active(True)` la enciende.
- `wlan.scan()` busca redes y devuelve una lista. En Wokwi debe aparecer **`Wokwi-GUEST`**: la red simulada de Wokwi,
  abierta y sin contraseña («It is an open access point - no password is required»).

Esto es justo lo que el Uno R3 no puede hacer solo: no trae wifi.

## Practica en cinco minutos

1. Corre `machine.freq()` y conviértelo a MHz y compáralo con los 16 MHz del Uno R3.
2. Corre `wlan.scan()` dos veces: ¿siempre aparece `Wokwi-GUEST`?
3. En `os.uname()`, busca el campo `version`: es la versión de MicroPython que trae la simulación.

## Avisos

- Si `Ctrl+C` no muestra `>>>`, haz clic otra vez dentro de la consola y repite.
- Los textos exactos de las respuestas cambian con la versión de MicroPython que use Wokwi; lo que importa es lo que se
  señala arriba: `ESP32` en `machine`, un número de hercios y `Wokwi-GUEST` en la lista.
- **Con una placa real:** el ESP32 trabaja a 3.3 V. No le conectes 5 V directo a sus pines.

---
Datos verificados el 21 de diciembre de 2026 en la referencia rápida del ESP32 y el módulo `os` de MicroPython, la guía
de wifi del ESP32 de Wokwi y la hoja de datos del ESP32 de Espressif (versión 5.3). Ayemi no tiene relación con
MicroPython, Wokwi ni Espressif.
