# El número que hizo explotar un cohete: Ariane 5, vuelo 501

El 4 de junio de 1996 despegó de Kourou el primer Ariane 5, el vuelo 501. Poco después de los 37 segundos de haber
encendido el motor principal (unos 30 segundos después del despegue), el cohete giró de golpe, se rompió y se activó su
autodestrucción. La causa: **un número de 64 bits que no cupo en uno de 16**.

Esta guía cuenta lo que dice el informe oficial y lo repite en pequeño con [`desborde.py`](desborde.py), para llegar a la
lección: **valida el rango antes de convertir**.

## Lo que pasó, según el informe

Todo lo de esta sección sale del informe de la junta de investigación que formaron la ESA y el CNES («ARIANE 5 · Flight
501 Failure · Report by the Inquiry Board», París, 19 de julio de 1996):
https://esamultimedia.esa.int/docs/esa-x-1819eng.pdf

1. **El número.** El sistema de referencia inercial (el que le dice al cohete dónde está y hacia dónde apunta) calculaba
   un valor llamado **BH** («Horizontal Bias», sesgo horizontal), ligado a la velocidad horizontal. Ese valor, guardado en
   **punto flotante de 64 bits**, se convertía a un **entero de 16 bits con signo** (§2.1).
2. **No cupo.** En el Ariane 5 la velocidad horizontal crece **cinco veces más rápido** que en el Ariane 4 (§3.1 p), así
   que BH salió más grande de lo que cabe en 16 bits. La conversión, escrita en Ada, lanzó un error («Operand Error») y
   **no estaba protegida**, aunque otras conversiones parecidas sí lo estaban (§2.1). De siete variables en riesgo se
   protegieron cuatro; se buscaba no pasar del 80 % de carga del procesador (§2.2).
3. **Código heredado.** El programa venía del Ariane 4. La parte que falló solo sirve **antes** del despegue, pero seguía
   corriendo unos 40 segundos de vuelo, por un requisito del Ariane 4 (§2.1, §3.1 m).
4. **Las dos guías, al mismo tiempo.** A los **36.7 s** del encendido se apagó la computadora del sistema de respaldo, y
   unos 0.05 s después la del activo: eran idénticas y fallaron por la misma razón (§3.1 e, f). La especificación decía
   que, ante cualquier error, el procesador se apagara (§2.2).
5. **La caída.** La computadora principal recibió datos de diagnóstico y los tomó como datos de vuelo; mandó las toberas
   al extremo para corregir un giro que no había pasado (§3.1 g, h). Con un ángulo de más de 20 grados, el cohete se
   rompió a los **39 s** del encendido y la autodestrucción se activó sola, como estaba diseñada, a 4 km de altura
   (§2.1, §3.1 i, j).

La junta lo resume así (§3.2): «The failure of the Ariane 501 was caused by the complete loss of guidance and attitude
information 37 seconds after start of the main engine ignition sequence (30 seconds after lift-off).»

Y recomienda, entre otras cosas (§4):

- **R5:** «Verify the range of values taken by any internal or communication variables in the software.» (Verifica el
  rango de valores de las variables internas y de comunicación.)
- **R3:** «Do not allow any sensor, such as the inertial reference system, to stop sending best effort data.» (Que ningún
  sensor deje de mandar su mejor estimación.)

## El desborde, en pequeño (en tu computadora)

[`desborde.py`](desborde.py) convierte números de 64 bits (los `float` de Python) a enteros de 16 bits con signo, que
solo guardan de −32768 a 32767, de dos maneras:

- **`sin_validar()`** convierte con `ctypes.c_int16` sin revisar nada. `ctypes` no revisa desbordes: se queda con los
  16 bits de abajo y devuelve **otro número, sin avisar**.
- **`a16()`** valida el rango antes de convertir: si el número no cabe, lo deja en el límite más cercano (**satura**) y
  el programa sigue con el mejor valor posible.

```python
def a16(x):
    x = max(-32768, min(x, 32767))
    return int(x)
```

Necesita Python 3 (probado con 3.12). Desde esta carpeta:

```text
python desborde.py
python desborde.py --comprobar
```

Lo que sale:

```text
 valor (64 bits) | sin validar |   a16()
-----------------------------------------
          1200.5 |        1200 |    1200
         32767.0 |       32767 |   32767
         40000.0 |      -25536 |   32767
         70000.0 |        4464 |   32767
        -50000.0 |       15536 |  -32768
```

**40000.0 es un valor de ejemplo:** el informe público no da el valor de BH.

**¿Por qué −25536?** 40000 en binario es `1001110001000000`: usa los 16 bits completos. En un entero de 16 bits **con
signo**, el primer bit es el signo, así que esos mismos 16 bits se leen como −25536.

**Dos maneras de fallar.** En el cohete, la conversión no dio un número equivocado: lanzó un error que nadie atrapó y la
computadora se apagó. En Python con `ctypes`, la conversión sin validar da un número equivocado y sigue como si nada. Las
dos se evitan igual: **revisa el rango antes de convertir y decide tú qué hacer** si no cabe (saturar, avisar o rechazar
el dato), en vez de dejar que lo decida el accidente.

## Para tomar en cuenta

- Saturar no siempre es la respuesta: a veces lo correcto es rechazar el dato o avisar. Lo importante es que **la
  decisión sea tuya y esté escrita** en el código.
- Pasa lo mismo al guardar en una base de datos con columnas de tamaño fijo, al mandar datos por un protocolo binario o
  al programar un microcontrolador con enteros de 8 o 16 bits.
- ¿Cuál es el peor bug que te ha tocado? Cuéntanos en los comentarios del video.

Verificado el 21 de diciembre de 2026 en el informe de la junta de investigación (París, 19 de julio de 1996) y en la
nota de prensa de la ESA del 23 de julio de 1996:
https://www.esa.int/Newsroom/Press_Releases/Ariane_501_-_Presentation_of_Inquiry_Board_report. Las imágenes del video
están dibujadas con código; no son del vuelo real. Ayemi no tiene relación con la ESA, el CNES ni Arianespace.
