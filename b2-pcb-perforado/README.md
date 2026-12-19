# Perfora tu PCB sin arrancar los pads

Ya planchaste y grabaste tu placa; falta perforarla. Es el paso donde más placas buenas se pierden: un pad que se
arranca o una broca que se rompe. Esta guía junta qué broca usar según la pata de cada componente, por qué el pad debe
ser mucho más grande que el barreno y cómo perforar para que salga a la primera.

Es la segunda guía de la serie «PCB en casa» (saga B). Viene de
[`b1-pcb-planchado/`](../b1-pcb-planchado/): tu PCB por planchado, a la primera.

**El reto del video:** misma broca, misma placa. ¿Por qué una se rompió? Mira las medidas de «El ejemplo» antes de
leer la respuesta.

## Qué broca, según la pata

La broca va un poco más grande que la pata del componente. La regla de KiCad para su biblioteca de huellas: el
barreno mide **la pata más ancha según su hoja de datos, más 0.2 mm**. Si la pata es cuadrada, cuenta su diagonal.

| Componente | Pata (hoja de datos) | Huella de KiCad (pad / barreno) | Broca |
|---|---|---|---|
| Resistencia de 1/4 W (Yageo CFR-25) | 0.55 ± 0.05 mm, redonda | 1.6 / 0.8 mm | **0.8 mm** |
| LED de 5 mm (Kingbright WP7113EC) | 0.5 mm, cuadrada (0.71 mm de diagonal); el fabricante recomienda barreno de 0.9 mm | 1.8 / 0.9 mm | **0.8 mm** entra justa; **0.9 mm** si la tienes |
| Tira de pines (header) de 2.54 mm (Samtec TSW) | poste de 0.64 mm, cuadrado (0.91 mm de diagonal); Samtec recomienda barreno de 1.02 mm | 1.7 / 1 mm | **1 mm** |
| Bornera de 5.08 mm (Phoenix Contact MKDS 1,5/ 2-5,08) | pin de 0.9 × 0.9 mm; el fabricante pide barreno de 1.3 mm | 2.6 / 1.3 mm | **1.3 mm** |

Antes de perforar, revisa la hoja de datos de **tu** componente: las patas cambian entre marcas y modelos.

## El pad, mucho más grande que el barreno

El **anillo** es el cobre que queda alrededor del barreno después de perforar. Es lo único que pega el pad a la placa.

- KiCad pide en sus huellas **al menos 0.15 mm** de anillo, pero eso es para placas de fábrica, con barrenos
  metalizados y taladro de precisión.
- **En casa, deja 0.5 mm o más** (criterio de taller): un pad de **2 mm o más** con broca de 0.8 a 1 mm. Es la misma
  medida de la guía del planchado.
- Cuentas rápidas: **anillo = (pad − barreno) ÷ 2**. Pad de 2.5 mm con broca de 1 mm: 0.75 mm. Pad de 1.2 mm con broca
  de 1 mm: 0.1 mm, y la broca se lo lleva.

## Cómo perforar (criterio de taller)

1. **Desde el lado del cobre, en el punto.** Si exportaste con marcas chicas de taladro
   ([`comandos.md`](comandos.md)), el grabado deja un punto al centro de cada pad: la broca se centra sola y no patina.
2. **Velocidad alta y poca presión.** Deja que la broca corte; el manual del Dremel lo dice así: «Let speed do the
   work!». Las brocas finas, sobre todo las de carburo, son duras pero frágiles: se rompen si las aprietas o las ladeas.
3. **Broca derecha, a 90°**, y la placa firme sobre una madera de sacrificio.
4. **Siempre con lentes de seguridad**, con protección lateral: una broca fina que se rompe sale volando, y las virutas
   también.

## El ejemplo: misma broca, misma placa

Las mismas placas de la guía del planchado (un LED, su resistencia y el conector de la pila, en 30 × 20 mm), ya
grabadas, las dos con pistas de 0.8 mm. Se perforan con la misma broca de 1 mm. Solo cambia el pad:

| Medida | Placa A | Placa B |
|---|---|---|
| Pad | 1.2 mm | 2.5 mm |
| Barreno | 1 mm | 1 mm |
| Anillo de cobre | 0.1 mm | 0.75 mm |

**La respuesta del reto:** se rompe **la A**. Con 0.1 mm de anillo (menos que los 0.15 mm que KiCad pide incluso para
fábrica), la broca se lleva el cobre y el pad se arranca. La B, con 0.75 mm, aguanta. Las placas del video son
ilustraciones a escala; es lo que vemos seguido en taller con anillos así de delgados.

## Pruébalo

- Abre tu placa en KiCad y revisa el pad más chico y su barreno: ¿cuánto anillo te queda? Ver
  [`comandos.md`](comandos.md).
- ¿Cuántas brocas has roto tú? Cuéntanos en los comentarios del video.

## Te ayudamos

En Ayemi te ayudamos con el diseño, la fabricación y el soldado de tu placa. La cotización es por mensaje:
https://ayemi.org/enlaces

Verificado el 19 de diciembre de 2026 en la documentación oficial de KiCad (sus convenciones de biblioteca, su
biblioteca de huellas y su manual 10.0), en las hojas de datos de Yageo, Samtec, Kingbright y Phoenix Contact, en el
manual del Dremel 3100 y en OSHA 1910.133. El anillo de 0.5 mm y la forma de perforar son criterio de taller de Ayemi.

## Documentación y fuentes

| Recurso | Enlace |
|---|---|
| KiCad: barreno de las huellas (KLC F7.6) | https://klc.kicad.org/footprint/f7/f7.6/ |
| KiCad: anillo mínimo (KLC F7.5) | https://klc.kicad.org/footprint/f7/f7.5/ |
| Biblioteca oficial de huellas de KiCad | https://gitlab.com/kicad/libraries/kicad-footprints |
| Pads en el editor de PCB de KiCad 10.0 | https://docs.kicad.org/10.0/en/pcbnew/pcbnew.html |
| `kicad-cli pcb export pdf` | https://docs.kicad.org/10.0/en/cli/cli.html |
| Resistencia Yageo CFR | https://yageogroup.com/content/Resource%20Library/Datasheet/YAGEO-CFR_DATASHEET.pdf |
| Barrenos recomendados de Samtec | https://www.samtec.com/support/pcb-hole-sizes/ |
| LED Kingbright WP7113EC | https://www.kingbrightusa.com/images/catalog/SPEC/WP7113EC.pdf |
| Bornera Phoenix Contact MKDS 1,5/ 2-5,08 | https://www.phoenixcontact.com/us/products/1715721 |
| Manual del Dremel 3100 | https://www.dremel.com/storage/en-us/3100-2-60-252124-original$pdf-275388-en-us.pdf |
| Protección de ojos (OSHA 1910.133) | https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.133 |
| Tu PCB por planchado, a la primera | [`b1-pcb-planchado/`](../b1-pcb-planchado/) |

Ayemi no tiene relación con KiCad, Yageo, Samtec, Kingbright, Phoenix Contact ni Dremel.

---
Guía: CC BY-SA 4.0 · ¿Tu prototipo necesita su propia placa? Lo construimos: https://ayemi.org/enlaces
