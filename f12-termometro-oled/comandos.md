# Tu OLED ahora es un termómetro · paso a paso

Guía del video. Aquí no hay comandos de terminal: todo se hace en Wokwi, en el navegador. Lo que se copia y pega tal
cual son tres archivos: [`sketch.ino`](sketch.ino), [`diagram.json`](diagram.json) y [`libraries.txt`](libraries.txt).

## 1. Los pasos en Wokwi

1. https://wokwi.com: proyecto nuevo de **ESP32** (con Arduino).
2. Pega `sketch.ino` y reemplaza `diagram.json`.
3. Crea `libraries.txt` con las tres librerías.
4. Botón verde y clic en el sensor.

## 2. Las librerías (`libraries.txt`)

```text
Adafruit SSD1306
Adafruit GFX Library
DHT sensor library for ESPx
```

En Wokwi, las librerías de terceros se piden en `libraries.txt`, una por línea. Las dos de Adafruit dibujan en la pantalla;
la tercera (DHTesp) lee el DHT22, y es la que Wokwi recomienda para el ESP32.

## 3. El programa, línea por línea

| Línea | Qué hace |
|---|---|
| `Adafruit_SSD1306 oled(128, 64, &Wire, -1);` | La pantalla: 128 × 64, por I2C (`Wire`), sin pin de reinicio (`-1`) |
| `DHTesp dht;` | El sensor |
| `dht.setup(15, DHTesp::DHT22);` | Le dice a la librería que el sensor es un DHT22 y está en el pin 15 |
| `oled.begin(SSD1306_SWITCHCAPVCC, 0x3C);` | Enciende la pantalla en la dirección I2C 0x3C |
| `TempAndHumidity d = dht.getTempAndHumidity();` | Lee las dos cifras: `d.temperature` y `d.humidity` |
| `if (dht.getStatus() != 0)` | Si el sensor falló, `getStatusString()` dice por qué en el monitor serie |
| `oled.clearDisplay();` | Borra el dibujo en la memoria del ESP32 |
| `renglon(0, "Temperatura", d.temperature, " C");` | Escribe «Temperatura» en letra chica y, debajo, la cifra en grande con un decimal |
| `renglon(36, "Humedad", d.humidity, " %");` | Lo mismo para la humedad, 36 puntos más abajo |
| `oled.display();` | Manda el dibujo a la pantalla por I2C. Sin esta línea no cambia nada |
| `delay(dht.getMinimumSamplingPeriod());` | Espera 2000 milisegundos: el DHT22 no se debe leer más seguido |

La función `renglon(y, nombre, valor, unidad)` junta los seis pasos de cada cifra: letra de tamaño 1 en la fila `y`
para el nombre, y letra de tamaño 2 doce puntos más abajo para el valor y su unidad.

En el ESP32, `Wire` usa por defecto SDA en el pin 21 y SCL en el pin 22: por eso la pantalla va ahí, igual que en el
video del gatito.

## 4. Pruébalo

- Haz clic en el DHT22 y mueve los deslizadores: la pantalla cambia en la siguiente lectura (cada 2 s).
- Cambia `" C"` por otra unidad o el texto de las etiquetas, y vuelve a pulsar el botón verde.
- ¿Quieres otro sensor en la pantalla? Cuéntanos cuál en los comentarios del video.

---
Guía: CC BY-SA 4.0 · Código: MIT
