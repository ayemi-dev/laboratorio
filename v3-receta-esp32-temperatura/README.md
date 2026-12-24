# Receta: un termómetro con ESP32

Video V3 del Laboratorio Ayemi, **pieza suelta** del experimento de estilo «Programa de cocina» (tercera receta, la
primera de hardware). Un ESP32 lee la temperatura y la humedad de un sensor DHT22 cada dos segundos y las escribe en
el monitor serie del Arduino IDE. Cuatro ingredientes, tres cables y un programa de 32 renglones.

## Ingredientes

| Cantidad | Ingrediente | Para qué |
|---|---|---|
| 1 | Placa de desarrollo **ESP32** (por ejemplo, una ESP32-DevKitC) | El «cocinero»: corre el programa |
| 1 | Sensor **DHT22** (también se vende como AM2302) | Mide temperatura y humedad |
| 3 | Cables (rojo, negro y amarillo, si los tienes) | Corriente, tierra y datos |
| 1 pizca | Resistencia de **10 kΩ** | Mantiene en alto la línea de datos (ver abajo) |
| 1 | Cable USB que pase datos | Para subir el programa y ver el monitor serie |

Y el código: [`sketch.ino`](sketch.ino).

## Qué se conecta con qué (3 cables y la pizca)

Mira el DHT22 de frente (la rejilla hacia ti, las patas hacia abajo): las patas se cuentan **1, 2, 3, 4 de izquierda a
derecha**.

| Cable | Pata del DHT22 | Va a la placa ESP32 | Por qué |
|---|---|---|---|
| Rojo | 1 · VDD (corriente) | **3V3** | El sensor acepta de 3.3 a 5.5 V |
| Amarillo | 2 · DATA (datos) | **GPIO 4** (en la placa dice `IO4`, `G4` o `D4`, según el fabricante) | Un pin de uso general que no interviene en el arranque |
| Negro | 4 · GND (tierra) | **GND** | La tierra común |
| — | 3 · NC | Nada | La hoja de datos lo marca como pata sin conexión |
| Pizca | Resistencia de 10 kΩ entre la pata 2 y la pata 1 | — | El ejemplo oficial de la librería de Adafruit la pide así |

**¿Por qué el GPIO 4 y no otro?** La hoja de datos del ESP32 (versión 5.3, julio de 2026) dice que los pines GPIO0,
GPIO2, MTDI (GPIO12), MTDO (GPIO15) y GPIO5 son **pines de arranque** (*strapping pins*): la placa los lee al
encender para decidir cómo arrancar. El GPIO 4 no está en esa lista, así que un sensor conectado ahí no estorba al
arrancar. Además, la guía de Espressif avisa que los GPIO 6 a 11 suelen ir a la memoria flash y que los GPIO 34 a 39
solo sirven como entrada.

**Sobre la resistencia:** el ejemplo `DHTtester` de la librería de Adafruit dice «Connect a 10K resistor from pin 2
(data) to pin 1 (power) of the sensor». La hoja de datos de Aosong (fabricante del AM2302, manual versión 1.1)
sugiere 5.1 kΩ para cables de menos de 30 m. Si tu sensor viene montado en una plaquita de 3 pines, revisa en la
página de quien te lo vendió si ya trae la resistencia.

**Con 3.3 V, cables cortos:** la misma hoja de datos de Aosong pide que, si alimentas el sensor con 3.3 V, el cable
no pase de 100 cm.

## Cocínalo

El paso a paso (instalar la placa y las librerías en el Arduino IDE, subir el programa y abrir el monitor serie) está
en [`comandos.md`](comandos.md).

Debe salir algo así en el monitor serie, a 115200 baudios (los números dependen de tu cocina):

```text
Listo: DHT22 en GPIO 4
Temperatura: 24.6 C
Humedad: 51.2 %
```

En el video, esa salida está marcada como **ejemplo**: se grabó sin placa conectada. El código sí es el real, el de
esta carpeta.

## El programa, línea por línea

| Línea | Qué hace |
|---|---|
| `#include <DHT.h>` | Trae la librería del sensor |
| `DHT sensor(4, DHT22);` | Crea el sensor: datos en el GPIO 4, modelo DHT22 |
| `Serial.begin(115200);` | Abre el monitor serie a 115200 baudios |
| `sensor.begin();` | Prepara el pin de datos |
| `delay(2000);` | Espera 2 s: la hoja de datos pide al menos 2 s entre lecturas |
| `sensor.readTemperature();` | Lee la temperatura en grados Celsius |
| `sensor.readHumidity();` | Lee la humedad relativa en % |
| `if (isnan(temperatura) \|\| isnan(humedad))` | Si la lectura falló, avisa y vuelve a intentar en la siguiente vuelta |
| `Serial.print(temperatura, 1);` | Escribe el número con un decimal |

## Para tomar en cuenta

- **Precisión del sensor real** (manual v1.1 de Aosong): ±0.5 °C típico (±1 °C máximo) y un rango de −40 a 80 °C.
- **Cada lectura es la anterior:** según la misma hoja de datos, el sensor entrega el resultado de la medición
  anterior; por eso el programa lee cada 2 s y descarta lo que falle.
- **¿Sin placa?** Puedes simular un DHT22 con un ESP32 en el navegador con la guía
  [`../f12-termometro-oled/`](../f12-termometro-oled/) (Wokwi).
- **¿DS18B20 en vez de DHT22?** También mide temperatura, pero usa otra librería y otro protocolo; esta receta es
  solo para el DHT22.

Verificado el 23 de diciembre de 2026 en la hoja de datos del ESP32 (Espressif, v5.3), en la guía de la
ESP32-DevKitC V4, en la guía de GPIO de ESP-IDF v6.1.1, en la hoja de datos del AM2302 (Aosong, manual v1.1) y en la
librería de Adafruit (versión 1.4.7).

## Fuentes

| Recurso | Enlace |
|---|---|
| Hoja de datos del ESP32 (Espressif, v5.3), sección 3 «Boot Configurations» | https://documentation.espressif.com/esp32_datasheet_en.pdf |
| Guía de la ESP32-DevKitC V4 (tabla de pines) | https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html |
| GPIO del ESP32 en ESP-IDF | https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/gpio.html |
| Hoja de datos del AM2302 (DHT22), manual v1.1 de Aosong | https://atta.szlcsc.com/upload/public/pdf/source/20161123/1479873083101.pdf |
| Hoja de datos del AM2302 en inglés (copia de Adafruit) | https://cdn-shop.adafruit.com/datasheets/Digital+humidity+and+temperature+sensor+AM2302.pdf |
| Librería DHT sensor library (Adafruit) | https://github.com/adafruit/DHT-sensor-library |
| Ejemplo `DHTtester` de esa librería | https://github.com/adafruit/DHT-sensor-library/blob/master/examples/DHTtester/DHTtester.ino |
| Adafruit Unified Sensor | https://github.com/adafruit/Adafruit_Sensor |
| Instalar el núcleo de Arduino para ESP32 | https://docs.espressif.com/projects/arduino-esp32/en/latest/installing.html |
| Núcleo de Arduino para ESP32 (versiones) | https://github.com/espressif/arduino-esp32/releases |

Ayemi no tiene relación con Espressif, Aosong, Adafruit ni Arduino.

---
Código: MIT · Guía: CC BY-SA 4.0 · ¿Tu prototipo necesita su propia placa? Lo construimos: https://ayemi.org/enlaces
