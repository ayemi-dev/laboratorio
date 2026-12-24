# Receta: un termómetro con ESP32 · paso a paso

Guía del video. Casi todo se hace en el **Arduino IDE** (gratis). Lo que se copia y pega tal cual: la dirección de las
placas del paso 1 y el programa [`sketch.ino`](sketch.ino).

## 0. Prepara la mesa

- Instala el Arduino IDE (versión 1.8 o más nueva; la 2 también sirve) desde https://www.arduino.cc/en/software
- Conecta los tres cables y la resistencia como dice la tabla de [`README.md`](README.md). **Hazlo con la placa
  desconectada del USB.**

## 1. Agrega las placas ESP32 al Arduino IDE

1. Abre la ventana de **Preferencias** (en Windows: Archivo → Preferencias).
2. En **URL adicionales del gestor de placas** pega esta dirección:

```text
https://espressif.github.io/arduino-esp32/package_esp32_index.json
```

3. Abre el **gestor de placas** (Herramientas → Placa → Gestor de placas), busca `esp32` e instala la plataforma
   **esp32** de Espressif Systems.
4. En Herramientas → Placa, elige tu placa (por ejemplo, **ESP32 Dev Module**).

## 2. Agrega las librerías

En el **gestor de librerías** (Herramientas → Gestionar bibliotecas), busca e instala:

```text
DHT sensor library
```

El IDE te ofrecerá instalar también su dependencia, **Adafruit Unified Sensor**: acepta («Install all»).

## 3. Pon la receta

Abre un programa nuevo (Archivo → Nuevo), borra lo que trae, pega el contenido de [`sketch.ino`](sketch.ino) y
guárdalo con el nombre `termometro`.

## 4. Al horno: súbelo

1. Conecta la placa por USB (con un cable que pase datos, no solo carga).
2. En Herramientas → Puerto, elige el puerto de la placa (`COM3`, `COM4`… en Windows; `/dev/ttyUSB0` o parecido en
   Linux y Mac).
3. Pulsa **Subir** (la flecha). Si se queda en «Connecting…», mantén apretado el botón `BOOT` de la placa hasta que
   empiece a escribir.

## 5. Sirve: el monitor serie

Abre Herramientas → **Monitor serie** y elige **115200 baudios** (la misma velocidad de `Serial.begin(115200);`).
Cada 2 segundos debe salir algo así:

```text
Listo: DHT22 en GPIO 4
Temperatura: 24.6 C
Humedad: 51.2 %
```

Sopla aire tibio sobre el sensor o tócalo con los dedos: la temperatura sube en las siguientes lecturas.

## Si algo no sale

| Lo que ves | Qué revisar |
|---|---|
| `No pude leer el DHT22: revisa los cables` | El amarillo en la pata 2 y en el GPIO 4; la resistencia entre las patas 1 y 2; el rojo en 3V3 y el negro en GND |
| Letras raras en el monitor serie | La velocidad: debe decir 115200 baudios |
| No aparece ningún puerto | Otro cable USB (muchos solo cargan) |
| Error `DHT.h: No such file or directory` | Falta la librería del paso 2 |

## Tres cambios para practicar

1. Cambia `delay(2000);` por `delay(5000);` para leer cada 5 s (nunca menos de 2000: el sensor no da para más).
2. Agrega la temperatura en Fahrenheit: `sensor.readTemperature(true)` la entrega así.
3. Pasa el cable amarillo a otro pin de uso general, por ejemplo el 18, y cambia el `4` de `DHT sensor(4, DHT22);`.

¿Qué receta de hardware cocinamos después? Cuéntanos en los comentarios del video.

---
Guía: CC BY-SA 4.0 · Código: MIT
