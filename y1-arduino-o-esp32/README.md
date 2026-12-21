# ¿Arduino o ESP32 para empezar?

Video de la serie **Microcontroladores** del Laboratorio Ayemi, contado como un podcast relámpago en dos voces: tres
preguntas rápidas y tres respuestas con datos de las hojas de datos oficiales. Aquí está todo, con su fuente.

En esta guía, **«Uno»** es el **Arduino UNO R3** y **«ESP32»** es el **ESP32 clásico** (la serie de la hoja de datos
de Espressif, no el S2, S3, C3 ni otros).

## Las tres preguntas

| Pregunta | Arduino UNO R3 | ESP32 | Lo que dice la fuente |
|---|---|---|---|
| ¿Cuál cuesta menos? | Depende de la tienda | Depende de la tienda | No damos precios: cambian por tienda y por si la placa es original o compatible. Compara lo que trae cada una por dentro: |
| ¿Qué trae por dentro? | **1** procesador ATmega328P de **8 bits** a **16 MHz**; 32 kB de flash y 2 kB de SRAM | **2 núcleos** Xtensa LX6 de **32 bits**, hasta **240 MHz**; 520 KB de SRAM | Uno: «AVR CPU at up to 16 MHz» · «32 kB Flash» · «2 kB SRAM» · ATmega328P: «8-bit AVR Microcontroller». ESP32: «Xtensa® single-/dual-core 32-bit LX6 microprocessor(s)» · «2 cores at 240 MHz» · «520 KB SRAM» |
| ¿Y el wifi? | **No** trae wifi ni Bluetooth | **Sí**: wifi 802.11 b/g/n y Bluetooth 4.2 con Bluetooth LE, **en el mismo chip** | ESP32: «ESP32 is a single 2.4 GHz Wi-Fi-and-Bluetooth combo chip» · «802.11b/g/n» · «Compliant with Bluetooth v4.2 BR/EDR and Bluetooth LE specifications». La lista de funciones del Uno R3 no tiene ninguna radio |
| ¿Cuál es más fácil? | Trabaja a **5 V** y Arduino lo llama su placa «más usada y documentada» | Trabaja a **3.3 V**; su máximo es **3.6 V** | Uno: diagrama de alimentación «+5V» → «ATMEGA328P-PU» · «get started with our most used and documented board; UNO». ESP32: tabla 5-2, típico «3.3» V · tabla 5-1, «Allowed input voltage» máx. «3.6» V |

**Nuestra respuesta:** ¿quieres aprender lo básico (LED, botones, sensores)? **Uno R3**. ¿Quieres que tu proyecto se
conecte a internet? **ESP32**.

### Ojo con los 5 V

Si vienes del Uno, lo normal es pensar en 5 V. El ESP32 no: Espressif avisa que pasarse de los valores máximos «may
cause permanent damage to the device», y el máximo es 3.6 V. Antes de conectar un sensor o un módulo, revisa a qué
voltaje trabaja.

### ¿Y si quiero un Uno con wifi?

Existe: el **UNO R4 WiFi**. Y lo curioso es cómo lo logra: «The UNO R4 WiFi also features an ESP32-S3 for
Wi-Fi®/Bluetooth® connectivity» (página oficial del UNO R4 WiFi). El wifi de ese Uno lo pone un ESP32.

### ¿Puedo programar el ESP32 con el Arduino IDE?

Sí. Espressif mantiene el núcleo de Arduino para el ESP32 («Arduino Core for ESP32 version 4.0.0 based on ESP-IDF
5.5») y explica cómo instalarlo «directly from the Arduino IDE». En nuestros videos de la saga F lo usamos con
MicroPython en Wokwi, que es gratis y no necesitas la placa.

## Pruébalo sin placa

En [`comandos.md`](comandos.md) hay una prueba de cinco minutos en Wokwi (gratis, en el navegador): le preguntas al
ESP32 en qué hardware corre, a qué frecuencia va su procesador y qué redes wifi ve.

## Archivos

| Archivo | Para qué |
|---|---|
| [`comandos.md`](comandos.md) | La prueba en Wokwi, línea por línea, y cómo leer cada respuesta |

## Fuentes

| Recurso | Enlace |
|---|---|
| Espressif · ESP32 Series Datasheet (versión 5.3, julio de 2026) | https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf |
| Espressif · página del ESP32 | https://www.espressif.com/en/products/socs/esp32 |
| Espressif · Arduino Core for ESP32 | https://docs.espressif.com/projects/arduino-esp32/en/latest/installing.html |
| Arduino · manual del UNO R3 (SKU A000066, modificado el 19/12/2026) | https://docs.arduino.cc/resources/datasheets/A000066-datasheet.pdf |
| Arduino · UNO R3 | https://docs.arduino.cc/hardware/uno-rev3/ |
| Arduino · UNO R4 WiFi | https://docs.arduino.cc/hardware/uno-r4-wifi/ |
| Microchip (Atmel) · ATmega328P | https://ww1.microchip.com/downloads/en/DeviceDoc/Atmel-7810-Automotive-Microcontrollers-ATmega328P_Datasheet.pdf |
| MicroPython · referencia rápida del ESP32 | https://docs.micropython.org/en/latest/esp32/quickref.html |
| Wokwi · wifi en el ESP32 | https://docs.wokwi.com/guides/esp32-wifi |

Datos verificados el 21 de diciembre de 2026 en la hoja de datos del ESP32 de Espressif (versión 5.3) y en el manual
del Arduino UNO R3 (modificado el 19 de diciembre de 2026). Ayemi no tiene relación con Arduino, Espressif, Microchip
ni Wokwi.

---
Guía: CC BY-SA 4.0 · ¿Necesitas tu página o tu sistema a la medida? Lo construimos: https://ayemi.org/enlaces
