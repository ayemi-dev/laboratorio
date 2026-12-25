# Expedientes del laboratorio

Video de la ronda de estilos del Laboratorio: **los experimentos de [ayemi.org/laboratorio](https://ayemi.org/laboratorio),
desclasificados uno por uno**. Esta guía es el archivo de los cuatro expedientes: qué es cada uno, dónde está en la
página, qué puedes tocar y dónde está lo que se puede revisar.

Revisada el **24 de diciembre de 2026** sobre la página en producción. Si algo cambió desde entonces, manda la página.

> «Nada entra al Laboratorio sin algo que se pueda revisar: un repositorio, un render, una demo o una cifra.»
> (ayemi.org/laboratorio)

## Los expedientes

| # | Expediente | Dónde está | Qué tocar | Qué se puede revisar |
|---|---|---|---|---|
| 01 | **Chispa**: ATmega328P para aprender a programar de 10 a 15 años, sin cables | [`ayemi.org/laboratorio#atmega328p`](https://ayemi.org/laboratorio#atmega328p) | Los botones **Perspectiva**, **Superior** e **Inferior** cambian la vista de la placa | [Diseño en GitHub](https://github.com/ayemi-dev/pcb-ayemi/tree/main/placas/entrenamiento-328p) |
| 02 | **Enlace**: ESP32 con WiFi para secundaria y prepa; mide temperatura y humedad y se controla desde el celular | [`ayemi.org/laboratorio#esp32`](https://ayemi.org/laboratorio#esp32) | Los mismos tres botones de vista | [Diseño en GitHub](https://github.com/ayemi-dev/pcb-ayemi/tree/main/placas/enlace-esp32s3) |
| 03 | **Impulso**: STM32 de 32 bits para la universidad, con USB nativo, depuración por SWD, sensor de movimiento y microSD | [`ayemi.org/laboratorio#stm32`](https://ayemi.org/laboratorio#stm32) | Los mismos tres botones de vista | [Diseño en GitHub](https://github.com/ayemi-dev/pcb-ayemi/tree/main/placas/impulso-stm32) |
| 04 | **WaBot**: avisos por WhatsApp que cualquier sistema programa con una petición HTTP | [`ayemi.org/laboratorio#wabot`](https://ayemi.org/laboratorio#wabot) | El enlace **Leer la documentación de la API** | [Documentación de la API](https://wabot-panel.vercel.app/docs) |

## En qué estado está cada uno

La página lo dice en cada tarjeta, y el video no promete más:

- **Las tres placas:** «Diseño completo · ERC y DRC en 0». Faltan «Diseño verificado · listo para fabricar» y «Fabricada
  y probada». Es decir: diseñadas y revisadas por el programa, **aún sin fabricar**.
- **WaBot:** «En operación para uso propio, con una sesión de WhatsApp Web». Falta la versión para clientes sobre la API
  oficial de WhatsApp Business.

## Las cifras de cada expediente

| Expediente | Medidas | Capas | Piezas | Vías |
|---|---|---|---|---|
| Chispa | 90 × 60 mm | 2 | 71 | 436 |
| Enlace | 90 × 60 mm | 2 | 65 | 425 |
| Impulso | 100 × 70 mm | 2 | 87 | 550 |

WaBot: 2 VMs de 1 GB de RAM cada una, unos 170 MB de RAM en el emisor (sin navegador), 1 mensaje cada 1.5 a 4 s y
0 puertos abiertos a internet (sale por Cloudflare Tunnel).

## Cómo abrir cada placa en tu computadora

El diseño de las placas es libre: el proyecto de KiCad, los Gerber, la BOM y el firmware están en el repositorio
[`ayemi-dev/pcb-ayemi`](https://github.com/ayemi-dev/pcb-ayemi). Los comandos para bajarlo y para fotografiar la página
están en [`comandos.md`](comandos.md).

## Archivos

- `README.md`: este archivo de expedientes.
- `comandos.md`: abrir cada expediente, fotografiar la página y bajar el diseño de las placas, un comando por renglón.

Video de la serie de estilos del Laboratorio Ayemi (pieza suelta).
