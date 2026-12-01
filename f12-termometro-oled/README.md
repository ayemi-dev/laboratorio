# Tu OLED ahora es un termómetro: ESP32, DHT22 y Wokwi

Video F12 de la saga **F · Microcontroladores** del Laboratorio Ayemi. Continúa la OLED del gatito
([`../f7-oled-animacion/`](../f7-oled-animacion/)): el mismo ESP32 y la misma pantalla SSD1306 de 128 × 64 por I2C,
ahora con un sensor DHT22 que mide temperatura y humedad. El ESP32 escribe las dos cifras en grande cada dos segundos.
Todo se simula gratis en el navegador con [Wokwi](https://wokwi.com), sin comprar nada.

## Qué se conecta con qué (7 cables)

| Pieza | Pin | Va al ESP32 |
|---|---|---|
| DHT22 | VCC | 3V3 |
| DHT22 | GND | GND |
| DHT22 | SDA (su cable de datos) | pin 15 |
| OLED SSD1306 | VCC | 3V3 |
| OLED SSD1306 | GND | GND |
| OLED SSD1306 | SDA (datos I2C) | pin 21 |
| OLED SSD1306 | SCL (reloj I2C) | pin 22 |

Ojo: el pin que Wokwi llama **SDA** en el DHT22 no es I2C. Es el único cable de datos del sensor, con su propio
protocolo de un hilo. Por eso va a otro pin (15) y no comparte el 21 con la pantalla.

## Ábrelo en Wokwi (en el navegador)

1. Entra a https://wokwi.com y abre un proyecto nuevo de **ESP32** (con Arduino).
2. Pega el contenido de [`sketch.ino`](sketch.ino) en `sketch.ino`.
3. Reemplaza `diagram.json` por [`diagram.json`](diagram.json) (el ESP32, el sensor, la pantalla y sus siete cables).
4. Crea un archivo `libraries.txt` con el contenido de [`libraries.txt`](libraries.txt).
5. Pulsa el botón verde. En el plan gratuito la compilación puede esperar en fila un momento.
6. Haz clic en el DHT22: se abre una ventanita con dos deslizadores. Mueve la temperatura o la humedad y mira cómo
   cambia la pantalla en la siguiente lectura.

En el monitor serie verás algo así (el sensor arranca en 24 °C y 40 %; luego, lo que pongas con los deslizadores):

```text
Termometro listo: DHT22 y OLED
Temperatura: 24.0 C, humedad: 40.0 %
```

El paso a paso del código está en [`comandos.md`](comandos.md).

## Para tomar en cuenta

- **Precisión (sensor real):** la hoja de datos del AM2302 (DHT22), manual v1.1 de Aosong, da ±0.5 °C típico (±1 °C
  máximo) en temperatura, ±2 %HR a 25 °C en humedad, un rango de −40 a 80 °C y una lectura cada 2 s como mínimo. En
  Wokwi el sensor da el valor que pones con el deslizador.
- **Librería del sensor:** Wokwi recomienda «DHT sensor library for ESPx» (DHTesp) para el ESP32. Su repositorio está
  archivado desde el 14 de abril de 2023 (ya no se mantiene), pero funciona en la simulación.
- **Dirección I2C:** Wokwi usa 0x3C, como muchos módulos. Si tu pantalla real no enciende, prueba con `0x3D` en
  `oled.begin(...)`.
- **Velocidad:** en Wokwi el ESP32 corre por defecto a unos 8 MHz; no afecta a este proyecto.

Verificado el 1 de diciembre de 2026 en la documentación oficial de Wokwi, en la librería DHTesp, en Adafruit y en
Espressif; la hoja de datos del AM2302 se consultó el 27 de noviembre de 2026.

## Programas y sitios

| Recurso | Enlace |
|---|---|
| El DHT22 en Wokwi | https://docs.wokwi.com/parts/wokwi-dht22 |
| La pantalla SSD1306 en Wokwi | https://docs.wokwi.com/parts/board-ssd1306 |
| El ESP32 en Wokwi (y `libraries.txt`) | https://docs.wokwi.com/guides/esp32 |
| Librería DHT sensor library for ESPx (DHTesp) | https://github.com/beegee-tokyo/DHTesp |
| Librería Adafruit SSD1306 | https://github.com/adafruit/Adafruit_SSD1306 |
| Pines I2C del ESP32 con Arduino | https://github.com/espressif/arduino-esp32/blob/master/variants/esp32/pins_arduino.h |
| Hoja de datos del AM2302 (DHT22), manual v1.1 de Aosong | https://atta.szlcsc.com/upload/public/pdf/source/20161123/1479873083101.pdf |
| La OLED con el gatito, video anterior | [`../f7-oled-animacion/`](../f7-oled-animacion/) |

Ayemi no tiene relación con Wokwi, Aosong, Adafruit, Espressif ni con el autor de DHTesp.

---
Código: MIT · Guía: CC BY-SA 4.0 · ¿Tu prototipo necesita su propia placa? Lo construimos: https://ayemi.org/enlaces
