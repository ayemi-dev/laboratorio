# Tu PCB por planchado, a la primera

El planchado (transferencia de tóner) es la forma más común de hacer una placa de circuito impreso en casa o en el
taller de la escuela: imprimes el diseño en láser, lo planchas sobre el cobre y el tóner protege el cobre mientras el
cloruro férrico disuelve el resto. Funciona, **si el diseño está hecho para planchado**. Esta guía junta las medidas
con las que una placa sale a la primera, y por qué.

Es la primera guía de la saga B (PCB). Viene del carrusel «Fabricar tu PCB: del prototipo a China», que comparó el
planchado con el fresado y con la fábrica.

**El reto del video:** mismo circuito, dos placas. ¿Cuál de las dos sobrevive al planchado? Mira las medidas de abajo
antes de leer la respuesta, al final de «El ejemplo».

## El método, en cuatro pasos

1. **Imprime** el diseño en una **impresora láser**, **en espejo** y **a escala 1:1** (al 100 %, sin «ajustar a la
   página»), sobre **papel satinado** (couché, de revista o especial para transferencia).
2. **Plancha** el papel sobre la placa de cobre **limpia** (fibra o lija fina, y sin tocar el cobre con los dedos). El
   calor funde el tóner y lo pega al cobre. Remoja y despega el papel.
3. **Graba** con cloruro férrico: el cobre cubierto por el tóner se queda; el descubierto se disuelve.
4. **Quita el tóner** (fibra o solvente) y **taladra**.

Cómo sacar el PDF en espejo y a escala desde KiCad: [`comandos.md`](comandos.md).

## Las medidas de taller (y su porqué)

Son **criterio práctico de taller**, no una norma: KiCad te deja poner el ancho de pista y la separación en las clases
de red, pero no dice qué aguanta el planchado. Con estas medidas revisamos las placas en Ayemi.

| Qué | Medida | Por qué |
|---|---|---|
| Pistas de señal | **0.6 a 0.8 mm o más** | Una pista delgada pierde tóner al planchar o se come por los lados al grabar, y queda cortada |
| Pistas de alimentación | **1 mm o más** | Llevan más corriente. Para el ancho exacto según la corriente, usa la calculadora de KiCad (Track Width, con fórmulas de IPC-2221) |
| Separación entre pistas, y entre pistas y pads | **0.5 mm o más** | Con menos, el tóner se embarra y une dos pistas: corto |
| Pads | **2 mm o más** | Dejan un anillo de cobre alrededor del barreno; con un pad chico, la broca se lleva el anillo y el pad se arranca |
| Barreno | **0.8 a 1 mm** | Lo justo para las patas de los componentes de agujero pasante comunes sin comerse el pad |
| Ángulos y texto | **Nada de pistas a 45° muy pegadas ni texto fino en el cobre** | En los ángulos cerrados y en los trazos finos es donde primero se pierde o se une el tóner |
| Impresora | **Láser, no de tinta** | El tóner es un polvo plástico que el calor funde y pega al cobre; la tinta no se transfiere así |
| Componentes con paso de 2.54 mm | **Patas abiertas a 5.08 mm, o pads ovalados** | Dos pads redondos de 2.5 mm a 2.54 mm de distancia casi se tocan |

## Seguridad con el cloruro férrico

Según la hoja de seguridad del cloruro férrico 415 de MG Chemicals (revisión del 4 de noviembre de 2025):

- Causa **daño grave en los ojos** (H318), **irrita la piel** (H315), puede **corroer metales** (H290) y es **dañino para
  la vida acuática** (H402).
- Usa **guantes, ropa de protección y protección de ojos** (P280): lentes de seguridad o goggles bien sellados.
- **No respires la neblina ni los vapores**: trabaja con ventilación. Si lo calientas, la hoja pide considerar una
  mascarilla.
- Si lo entibias para que grabe más rápido: **de 35 a 55 °C y nunca más de 55 °C**.
- **Si cae en los ojos:** enjuaga con agua al menos 30 minutos, quita los lentes de contacto si es fácil, y llama al
  centro de toxicología o al médico de inmediato.
- **El cloruro usado no va al drenaje:** lleva cobre disuelto. Entrégalo como residuo según las reglas de tu localidad.

Lee la hoja de seguridad de **tu** producto: cada marca tiene la suya.

## El ejemplo: mismo circuito, dos placas

Un LED, su resistencia y el conector de la pila, en una placa de 30 × 20 mm de una sola cara. Las dos placas tienen los
componentes y las pistas en el mismo lugar; solo cambian los anchos y los pads:

| Medida | Placa A | Placa B |
|---|---|---|
| Ancho de pista | 0.25 mm | 0.8 mm |
| Pad | 1.2 mm | 2.5 mm |
| Barreno | 0.8 mm | 0.8 mm |
| Anillo de cobre alrededor del barreno | 0.2 mm | 0.85 mm |

**La respuesta del reto:** sobrevive **la B**. En la A, las pistas de 0.25 mm se cortan (pierden tóner o se comen al
grabar) y los pads de 1.2 mm se arrancan al taladrar: con un barreno de 0.8 mm solo quedan 0.2 mm de anillo. Las placas
del video son ilustraciones a escala; es lo que vemos seguido en taller con medidas así.

Ojo: la A no es una «mala placa». En una fábrica de PCB se fabrican pistas mucho más delgadas. Es mala **para
planchado**.

## Pruébalo

- Abre tu placa en KiCad y revisa el ancho de pista más delgado y el pad más chico. ¿Pasan las medidas de la tabla?
- Pon las medidas en la clase de red `Default` y corre el revisor de reglas (DRC): ver [`comandos.md`](comandos.md).
- ¿Ya hiciste una placa por planchado? ¿Qué te salió mal? Cuéntanos en los comentarios del video.

## Te ayudamos

En Ayemi te ayudamos desde el diseño, la fabricación de tu PCB por este método, hasta el soldado de los componentes.
También revisamos tu diseño y te lo dejamos listo para planchar: en espejo, a escala 1:1 y en PDF. La cotización es por
mensaje: https://ayemi.org/enlaces

Verificado el 11 de diciembre de 2026 en la documentación oficial de KiCad 10.0 y en la hoja de seguridad del cloruro
férrico 415 de MG Chemicals. Las medidas para planchado son criterio de taller de Ayemi.

## Documentación y fuentes

| Recurso | Enlace |
|---|---|
| Clases de red, restricciones y DRC en KiCad | https://docs.kicad.org/10.0/en/pcbnew/pcbnew.html |
| `kicad-cli pcb export pdf` y `pcb drc` | https://docs.kicad.org/10.0/en/cli/cli.html |
| Calculadora de ancho de pista de KiCad | https://docs.kicad.org/10.0/en/pcb_calculator/pcb_calculator.html |
| Cloruro férrico 415 (MG Chemicals) | https://mgchemicals.com/products/circuit-board-design/copper-etchants/ferric-chloride-etching/ |
| Hoja de seguridad del 415 | https://mgchemicals.com/downloads/msds/01%20English%20Can-USA%20SDS/sds-415-l.pdf |
| Tu primera placa en KiCad | [`f5-kicad-primera-placa/`](../f5-kicad-primera-placa/) |

Ayemi no tiene relación con KiCad ni con MG Chemicals.

---
Guía: CC BY-SA 4.0 · ¿Tu prototipo necesita su propia placa? Lo construimos: https://ayemi.org/enlaces
