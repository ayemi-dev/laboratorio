# Solo una está bien: soldadura buena contra soldadura fría

Ya tienes tu placa planchada y perforada. Falta soldar los componentes, y ahí está la falla más común de quien empieza:
la **soldadura fría**. Se ve bien de lejos, pero el estaño no se pegó al cobre ni a la terminal, y el circuito no
prende o falla a ratos. Esta guía te enseña a reconocerla a simple vista y a hacer una buena, en cuatro pasos.

Es la tercera guía de la serie «PCB en casa» de la saga B: primero
[la placa por planchado](../b1-pcb-planchado/), luego [el perforado](../b2-pcb-perforado/) y ahora el soldado de componentes de agujero
pasante (THT).

**El reto del video:** tres soldaduras en la misma placa, A, B y C. Solo una está bien. ¿Cuál? Mira la tabla de abajo
antes de leer la respuesta, al final de «El ejemplo».

## Cómo se reconoce

| Cómo se ve | Qué es | Qué significa |
|---|---|---|
| **Brillante, cóncava como un cono**, cubre el pad de borde a borde y sube por la terminal | **Buena** | El estaño mojó el cobre y la terminal, y se extendió. HAKKO la compara con la falda del monte Fuji |
| **Opaca y rugosa**, en bola sobre la terminal, sin extenderse por el pad; a veces agrietada | **Fría** | El estaño no mojó: la unión no se calentó lo suficiente, o se movió antes de enfriarse. HAKKO dice que es la falla más común |
| Cóncava pero **baja**: no cubre la terminal y el barreno queda a medias | **Poco estaño** | Le faltó estaño: la terminal queda expuesta y la unión es débil |

## Cómo se hace, en cuatro pasos

1. **Calienta el pad y la terminal juntos.** Apoya la punta del cautín de modo que toque **a la vez** el cobre del pad y
   la terminal. En el taller contamos **2 a 3 s** con la punta limpia y caliente (es nuestra regla, no un dato del
   fabricante ni de la norma: HAKKO dice «cuando las dos partes pasan un poco del punto de fusión del estaño»).
2. **Mete el estaño del lado contrario a la punta**, poco a poco. Que lo funda la unión caliente, no el cautín: así
   moja el cobre y la terminal.
3. **Retira primero el estaño y luego el cautín.** Si quitas el cautín antes, el estaño se solidifica pegado al
   alambre.
4. **Corta el sobrante** de la terminal con pinzas de corte, justo arriba de la soldadura, sin tirar de ella.

Paso a paso para tener junto al banco: [`comandos.md`](comandos.md).

## Si te quedó fría

Recalienta la unión, con un poco de fundente, hasta que el estaño fluya y moje el pad y la terminal; retira el cautín y
no muevas la pieza hasta que enfríe. Si le falta estaño, agrégale con los mismos pasos. Si el pad se levantó, no lo
fuerces: es más fácil arreglarlo con un puente de alambre. (Criterio de taller.)

## Seguridad

- **Ventila.** El fundente de resina que trae el alambre se evapora y echa humo al soldar; respirarlo en cantidad por
  mucho tiempo hace daño (HAKKO). Trabaja con la ventana abierta o un extractor, y no pongas la cara sobre el humo.
- **Si tu estaño lleva plomo** (como el clásico 63/37, que funde a 183 °C), **lávate bien las manos** al terminar y no
  comas ni bebas mientras sueldas: el plomo no debe entrar al cuerpo.
- El cautín va siempre en su base; nunca sobre la mesa.

## El ejemplo: tres soldaduras, la misma placa

La placa de una cara de [B1](../b1-pcb-planchado/): pad de 2.5 mm, barreno de 0.8 mm y una terminal de 0.6 mm, vista
en corte y volteada como se suelda (el cobre arriba).

| | A | B | C |
|---|---|---|---|
| Brillo | opaca | brillante | brillante |
| Forma | bola | cóncava, en cono | cóncava, baja |
| ¿Cubre el pad? | no: el cobre queda al aire | sí, de borde a borde | no del todo |
| ¿Llena el barreno? | no | sí | a medias |

**La respuesta del reto:** está bien **la B**. La A está fría: opaca, en bola y agrietada. A la C le falta estaño: la
terminal queda expuesta. Las soldaduras del video son ilustraciones propias en corte lateral, no fotos.

## ¿Y la norma?

La **IPC-A-610** (revisión J, marzo de 2024; reemplaza a la H de septiembre de 2020) es la norma con la que la industria
electrónica acepta o rechaza uniones soldadas. Su índice público tiene apartados como «Cold Connection» (conexión
fría), «Nonwetting» (falta de mojado), «Fractured Solder» (soldadura fracturada) y «Unsupported Holes» (barrenos sin
metalizar, como los de una placa hecha en casa). Sus criterios completos **no son públicos**, así que aquí no citamos
ninguna cifra de ella: lo de esta guía sale de la guía de HAKKO y de nuestro taller.

## Pruébalo

- Toma una placa que ya soldaste y revisa cada unión con la tabla de «Cómo se reconoce». ¿Cuántas son B?
- Repasa las frías con los pasos de «Si te quedó fría».
- ¿Cuál fue tu primera soldadura? Cuéntanos en los comentarios del video.

## Te ayudamos

En Ayemi te ayudamos desde el diseño de tu PCB, su fabricación, hasta el soldado de los componentes. La cotización es
por mensaje: https://ayemi.org/enlaces

Verificado el 19 de diciembre de 2026 en la guía educativa de HAKKO («Hikaru's diary on learning to solder») y en el
índice público de IPC-A-610J. Los 2 a 3 s y el arreglo de una fría son criterio de taller de Ayemi.

## Documentación y fuentes

| Recurso | Enlace |
|---|---|
| HAKKO: cómo se ve una buena soldadura y la fría | https://www.hakko.com/english/hikaru/pages/story4.html |
| HAKKO: soldar en placa (calentar, estaño del lado contrario, cortar el sobrante) | https://www.hakko.com/english/hikaru/pages/story5.html |
| HAKKO: retirar el estaño y luego el cautín | https://www.hakko.com/english/hikaru/pages/story6.html |
| HAKKO: fallas comunes (fría, poco estaño, exceso) | https://www.hakko.com/english/hikaru/pages/topic1.html |
| HAKKO: ventilación y humo del fundente | https://www.hakko.com/english/hikaru/pages/story3.html |
| Índice público de IPC-A-610J | https://www.electronics.org/TOC/IPC-A-610J_TOC.pdf |
| La placa por planchado | [`b1-pcb-planchado/`](../b1-pcb-planchado/) |
| El perforado sin arrancar los pads | [`b2-pcb-perforado/`](../b2-pcb-perforado/) |

Ayemi no tiene relación con HAKKO ni con IPC.

---
Guía: CC BY-SA 4.0 · ¿Tu prototipo necesita su propia placa? Lo construimos: https://ayemi.org/enlaces
