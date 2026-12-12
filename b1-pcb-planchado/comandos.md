# Tu PCB por planchado · paso a paso en KiCad

Guía del video. Las medidas son las de [`README.md`](README.md) (criterio de taller, no norma). Los comandos son de
`kicad-cli`, la línea de comandos que viene con KiCad, según su documentación oficial de la versión 10.0.

## 1. Pon las medidas en tu placa

En el editor de PCB: **File › Board Setup › Net Classes**. Cada clase de red tiene su separación de cobre (clearance) y
su ancho de pista (track width); son los valores que KiCad usa al trazar.

| Clase | Clearance | Track Width |
|---|---|---|
| `Default` (señal) | 0.5 mm | 0.8 mm |
| Una clase nueva para la alimentación (por ejemplo, `Alimentacion`) | 0.5 mm | 1 mm o más |

Asigna a la clase de alimentación las redes de la pila o la fuente. Los pads: 2 mm o más, con barreno de 0.8 a 1 mm
(se cambian en las propiedades de cada pad, con doble clic sobre él).

## 2. Revisa las reglas (DRC)

En el editor: **Inspect › Design Rules Checker**. O desde la terminal, en la carpeta de tu proyecto (cambia
`placa.kicad_pcb` por el nombre de tu archivo):

```text
kicad-cli pcb drc --output drc.rpt placa.kicad_pcb
```

El reporte queda en `drc.rpt`.

## 3. Exporta el PDF para planchar

**En espejo, a escala 1:1, en blanco y negro, con la capa de cobre y el contorno, y marcas chicas de taladro** (un
punto sin cobre en el centro de cada pad que guía la broca).

**¿Espejo o no?** La regla de taller: **en el papel, el diseño se ve al revés de como debe quedar sobre el cobre**,
porque al planchar el papel se voltea. En KiCad depende de la capa:

- **Cobre de abajo (`B.Cu`)**, lo usual en placas de una cara con componentes de agujero pasante: KiCad lo muestra visto
  desde arriba, ya invertido; se exporta **sin** `--mirror`.
- **Cobre de arriba (`F.Cu`)**: se exporta **con** `--mirror`.

Cobre de abajo (sin espejo):

```text
kicad-cli pcb export pdf --layers B.Cu,Edge.Cuts --black-and-white --drill-shape-opt 1 --scale 1 --mode-single --output planchado-bcu.pdf placa.kicad_pcb
```

Cobre de arriba (en espejo):

```text
kicad-cli pcb export pdf --layers F.Cu,Edge.Cuts --mirror --black-and-white --drill-shape-opt 1 --scale 1 --mode-single --output planchado-fcu.pdf placa.kicad_pcb
```

**Prueba rápida:** si tu placa tiene un texto grueso en el cobre (por ejemplo, «B1» de 3 mm de alto), en el papel debe
leerse **al revés**. Y al imprimir, elige **tamaño real / 100 %**, nunca «ajustar a la página»; mide con una regla un
tramo conocido (por ejemplo, el contorno de la placa) antes de planchar.

## 4. Los cuatro pasos

1. Láser, en espejo, 1:1, papel satinado
2. Planchas sobre cobre limpio
3. Cloruro férrico: el tóner protege
4. Quitas el tóner y taladras

Con el cloruro férrico: **guantes, lentes y ventilación**, y el cloruro usado no va al drenaje (detalles en
[`README.md`](README.md)).

## 5. Pruébalo

- Corre el DRC con la clase `Default` en 0.8 mm y 0.5 mm: ¿qué pistas de tu placa marca?
- ¿Ya hiciste una placa por planchado? ¿Qué te salió mal? Cuéntanos en los comentarios del video.

---
Guía: CC BY-SA 4.0
