# El primer bug era real

Saga G · Herramientas de desarrollador, del Laboratorio Ayemi. En el video, un cómic en tinta blanco y negro cuenta la
polilla que el equipo de la Harvard Mark II encontró trabada en un relé el 9 de septiembre de 1947 y que pegó en su
bitácora con la nota «First actual case of bug being found». Aquí está lo que dicen las fuentes oficiales, lo que **no**
dicen, y un programa para cazar un relé trabado por mitades, como se cazan los bugs hoy.

## Lo que pasó

| Dato | Lo que dice la fuente | Fuente oficial |
|---|---|---|
| Fecha y máquina | «On September 9, 1947, a team of computer scientists and engineers reported a moth caught between the relay contacts of the Harvard Mark II computer in Cambridge, Massachusetts.» | [Computer History Museum, This Day in History](https://www.computerhistory.org/tdih/september/9/) |
| La nota | «“First actual case of bug being found,” one of the team members wrote in the log.» | misma página |
| Hora y lugar exactos | En la foto de la bitácora: a las «1545», «Relay #70 Panel F (moth) in relay.» | [Computer History Museum, catálogo 102640477](https://www.computerhistory.org/collections/catalog/102640477) |
| La palabra ya existía | «[…] in the 1800s, the term “bug” is still used widely to describe a mistake or failure in a technical system.» | [Computer History Museum, This Day in History](https://www.computerhistory.org/tdih/september/9/) |
| Dónde está la bitácora | El Smithsonian guarda la bitácora con la polilla pegada («Log Book With Computer Bug», 1947) | [Smithsonian, Museo Nacional de Historia Estadounidense](https://americanhistory.si.edu/collections/object/nmah_334663) |

Revisado el 23 de diciembre de 2026. Donde va «[…]» la cita trae el nombre de una persona: en el Laboratorio no
publicamos nombres personales; la cita completa está en el enlace.

## Letra chica (para no decir de más)

- **No es el origen de la palabra «bug».** Ya se usaba en el siglo XIX para fallas técnicas. Por eso la nota dice «first
  **actual** case»: el chiste es que esta vez el bug era un insecto de verdad.
- **No sabemos quién escribió la nota.** La fuente dice «one of the team members». El Smithsonian aclara que esa
  bitácora probablemente no era de la persona a la que muchas veces se le atribuye la historia, aunque el equipo de la
  Mark II ayudó a popularizar el término.
- **No fue «el primer error de la historia del cómputo».** Fue el primer caso documentado de un bug que era un insecto.
- La simulación de `bitacora.py` es un ejercicio: el panel de 100 relés no reproduce el cableado real de la Mark II.
- En el video, las viñetas, la polilla, la música y los efectos están hechos con código para la ocasión: no son imágenes
  de archivo ni imitan ningún cómic ni personaje.

## Córrelo tú

Los pasos están en [`comandos.md`](comandos.md). Solo necesitas Python 3; el programa no usa internet ni cambia nada en
tu computadora: solo imprime.

Ayemi no tiene relación con el Computer History Museum, el Smithsonian ni la Universidad de Harvard.
