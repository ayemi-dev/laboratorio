# Nos pidieron este proyecto en 3 días y dijimos que NO

**Caso real · datos anónimos.** A Ayemi le pidieron cotizar una balanza **ball and plate** (una bola sobre una placa
que se inclina en dos ejes, con dos servos) con **control PID**, para entregarse en **tres días**. Dijimos que no, y no
por falta de ganas: propusimos una alternativa que sí cabía en el tiempo.

Es la primera guía de la saga R (casos reales de Ayemi). No hay nombres, escuela, materia ni fechas: lo que importa es
lo que el caso enseña a alumnos y profes.

## Por qué no en tres días

- **Son dos ejes a la vez sobre un sistema inestable.** El ball and plate es la versión en dos ejes del ball and beam,
  y el ball and beam ya es inestable sin control: la bola rueda hasta salirse por la orilla.
- **Holgura mecánica.** En el taller lo vemos: con un milímetro de holgura en las rótulas o en los brazos de los
  servos, la placa no responde fino y la bola nunca se queda quieta en el centro.
- **Ruido de la pantalla táctil.** Muchas balanzas de escuela miden la posición de la bola con una pantalla táctil
  resistiva. Esas pantallas recogen ruido (de la pantalla, de las vibraciones del panel, de descargas) y hay que
  promediar o filtrar varias lecturas y calibrarlas contra la placa (notas de Texas Instruments SBAA155A y SLYT277).
- **Sintonizar el PID lleva días.** En la teoría es sencillo; en la práctica, con dos ejes, holgura y ruido, son días
  de pruebas.

La holgura, el uso de la pantalla táctil como sensor y los días de sintonización son **criterio de taller de Ayemi**,
no una norma.

## La alternativa: ball and beam

Un **balancín de un solo eje** (ball and beam): un riel, una bola y un servo. Sí se arma y se sintoniza a tiempo, y
deja aprender lo mismo del control: qué hace cada ganancia, por qué la bola oscila y cómo se frena. Cuando eso sale,
pasar a dos ejes es el siguiente proyecto, con su propio tiempo.

## La simulación

[`simulacion_ball_and_plate.py`](simulacion_ball_and_plate.py) es la del video: la bola sobre la placa vista desde
arriba, en pantalla dividida. A la izquierda, **PID sin sintonizar**; a la derecha, **PID sintonizado**. Cómo correrla:
[`comandos.md`](comandos.md).

**El modelo es sencillo, a propósito:**

- La bola rueda sin resbalar: por eje, su aceleración es **a = (5/7) · g · sen(θ)**, donde θ es la inclinación de la
  placa. El 5/7 sale de que la inercia de giro de la bola se suma a la de traslación.
- Un PID para el eje x y otro para el eje y, con las mismas ganancias.
- El servo tarda un poco en llegar al ángulo pedido (0.08 s) y la placa no pasa de 12°.
- La posición se lee 50 veces por segundo con 1.5 mm de ruido, como una pantalla táctil.
- **No hay holgura, fricción ni rebotes.** Con ellos, una balanza real es más difícil que esta simulación.

| Lado | Kp | Ki | Kd | Qué pasa |
|---|---|---|---|---|
| Sin sintonizar | 0.3 | 0.05 | 0 | La bola oscila cada vez más y **se sale a los 3.99 s** |
| Sintonizado | 0.55 | 0.05 | 0.35 | La bola **vuelve al centro** y queda a menos de 5 mm desde los 2.52 s |

Las ganancias están en radianes de inclinación de la placa por metro de error (Kp), por metro·segundo (Ki) y por
metro/segundo (Kd).

### Qué cambia al mover Kp, Ki y Kd

Prueba con `--kp`, `--ki` y `--kd` (cambian el lado izquierdo; el derecho se queda como referencia). Esto es lo que
nos salió en 10 s de simulación, partiendo del lado sintonizado:

| Cambio | Qué pasa |
|---|---|
| **Kd = 0** (Kp 0.3) | Nada frena a la bola: cada vaivén es más grande y se sale |
| **Kd = 0.2** (Kp 0.3) | Ya no se sale: queda al centro desde los 3.71 s |
| **Kd = 0.1** | Sigue oscilando: a los 10 s aún se mueve más de 30 mm |
| **Kd = 1.0** | Frena de más: se arrastra hacia el centro y no baja de 5 mm en 10 s |
| **Kp = 0.2** | Empuja poco: llega al centro hasta los 9.89 s |
| **Kp = 1.5** | Empuja fuerte: llega antes, pero con más vaivén (al centro desde 3.57 s) |
| **Ki = 0.5** | La integral se acumula y la bola se pasa del centro: al centro desde 4.32 s |
| **Ki = 0** | Al centro desde 1.90 s: aquí la placa está perfecta y no hay desfase que corregir |

**La lección:** Kp empuja hacia el centro, Kd frena y Ki corrige un desfase que dure (una placa desnivelada, un servo
que no llega). Cada una cambia a las otras: por eso sintonizar lleva tiempo, y en una balanza real, con holgura y
ruido, mucho más.

## ¿Cabe mi proyecto en el tiempo que tengo?

Antes de aceptar un plazo (o de ponerlo), pasa por esta lista. Si en algún renglón la respuesta es «no sé», ese
renglón es el que se come los días.

- [ ] **Mecánica:** ¿las piezas ya existen o hay que diseñarlas, imprimirlas o cortarlas? ¿Tengo tiempo de rehacer una
  pieza que salga mal? ¿Revisé holguras?
- [ ] **Electrónica:** ¿tengo todos los componentes en la mano, o hay que comprarlos y esperarlos? ¿Hay placa que
  diseñar y fabricar? ¿La fuente aguanta los motores?
- [ ] **Control:** ¿cuántos ejes? ¿Ya tengo el modelo o una simulación? ¿Cuánto tiempo dejé para sintonizar con el
  sistema real?
- [ ] **Interfaz:** ¿hay pantalla, aplicación o botones? ¿El sensor (pantalla táctil, cámara, potenciómetro) ya da
  lecturas limpias y calibradas?
- [ ] **Pruebas:** ¿dejé al menos un día completo para probar, fallar y corregir antes de la entrega?

Si no cabe, se vale **recortar el alcance** (un eje en vez de dos, una versión simulada primero) y decirlo a tiempo.
Eso también es ingeniería.

## Pruébalo

- Corre la simulación y busca tus propias ganancias para que la bola llegue al centro antes de 2 s.
- Pasa tu proyecto actual por la lista de arriba. ¿Qué renglón te faltaba?
- ¿Cuánto tiempo te dieron para tu último proyecto? Cuéntanos en los comentarios del video.

## Fuentes (consultadas el 15 de diciembre de 2026)

- Quanser, «2 DOF Ball Balancer»: https://www.quanser.com/products/2-dof-ball-balancer/
- Quanser, «Ball and Beam»: https://www.quanser.com/products/ball-and-beam/
- M. Bodson, Universidad de Utah, «Ball and Beam» (el factor 5/7 y el doble integrador):
  https://my.ece.utah.edu/~bodson/fun/bbeam.pdf
- Control Tutorials for MATLAB, «Ball & Beam Modeling» (inestable en lazo abierto):
  https://www.ece.ualberta.ca/~tchen/ctm/examples/ball/ball.html
- MathWorks, «What Is PID Control?»: https://www.mathworks.com/discovery/pid-control.html
- Texas Instruments, SBAA155A, «Reducing Analog Input Noise in Touch Screen Systems»: https://www.ti.com/lit/pdf/sbaa155
- Texas Instruments, «Calibration in touch-screen systems» (Analog Applications Journal, 3Q 2007):
  https://www.ti.com/lit/pdf/slyt277

Ayemi no tiene relación con Quanser, MathWorks ni Texas Instruments.

**¿Tienes un proyecto en puerta (electrónica, PCB, diseño 3D o programación)?** Escríbenos con tiempo:
https://ayemi.org/enlaces
