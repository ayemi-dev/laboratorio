# Perfora tu PCB · paso a paso en KiCad

Guía del video. Las medidas son las de [`README.md`](README.md). Los comandos son de `kicad-cli`, la línea de comandos
que viene con KiCad, según su documentación oficial de la versión 10.0.

## 1. Revisa el pad y el barreno de cada huella

En el editor de PCB, doble clic sobre un pad: en sus propiedades están el tamaño del pad y el del barreno (hole).

| Componente | Barreno | Pad para planchado (anillo de 0.5 mm o más) |
|---|---|---|
| Resistencia de 1/4 W | 0.8 mm | 2 mm o más |
| LED de 5 mm | 0.8 o 0.9 mm | 2 mm (a 2.54 mm entre patas quedan 0.54 mm de separación; para pads más grandes, ábrele las patas a 5.08 mm) |
| Tira de pines de 2.54 mm | 1 mm | 2 mm (quedan 0.54 mm entre pads: no pases pistas entre ellos) |
| Bornera de 5.08 mm | 1.3 mm | 2.5 mm o más |

La cuenta: **anillo = (pad − barreno) ÷ 2**. Si te da menos de 0.5 mm, agranda el pad.

## 2. Exporta el PDF con marcas chicas de taladro

Las **marcas chicas** dejan un punto sin tóner al centro de cada pad; el cloruro lo graba y ese punto guía la broca.
Es la opción `--drill-shape-opt 1` (el mismo comando de la guía del planchado). Cambia `placa.kicad_pcb` por el nombre
de tu archivo.

Cobre de abajo (`B.Cu`, lo usual en una cara; sin espejo):

```text
kicad-cli pcb export pdf --layers B.Cu,Edge.Cuts --black-and-white --drill-shape-opt 1 --scale 1 --mode-single --output planchado-bcu.pdf placa.kicad_pcb
```

Cobre de arriba (`F.Cu`; en espejo):

```text
kicad-cli pcb export pdf --layers F.Cu,Edge.Cuts --mirror --black-and-white --drill-shape-opt 1 --scale 1 --mode-single --output planchado-fcu.pdf placa.kicad_pcb
```

Por qué espejo o no: [`../b1-pcb-planchado/comandos.md`](../b1-pcb-planchado/comandos.md).

## 3. Perfora

1. Placa firme, con el **cobre hacia arriba**, sobre una madera de sacrificio.
2. **Lentes de seguridad** puestos.
3. Broca derecha, a 90°, en el **punto** de cada pad.
4. **Velocidad alta, poca presión:** deja que la broca corte.
5. Primero todos los barrenos de 0.8 mm, luego los de 1 mm y al final los de 1.3 mm: un cambio de broca por tamaño.

## 4. Pruébalo

- Busca en tu placa el pad con menos anillo. ¿Pasa de 0.5 mm?
- ¿Cuántas brocas has roto tú? Cuéntanos en los comentarios del video.

---
Guía: CC BY-SA 4.0
