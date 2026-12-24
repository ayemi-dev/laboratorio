# Una base de datos de papel: tabla, fila, llave primaria, SELECT, WHERE y JOIN

Una base de datos explicada con un fichero de papel. El fichero es el de un taller: qué piezas hay, cuántas y en qué
cajón están.

| En papel | En la base de datos | En este fichero |
|---|---|---|
| **Una caja de fichas** | Una **tabla** | `piezas` y `cajones` ([`fichero.sql`](fichero.sql)) |
| **Una ficha** | Una **fila** | `3 · Servo · 4 · cajón 2` |
| **El sello de la ficha** | La **llave primaria** | la columna `id`: no hay dos fichas con el mismo sello |
| **La mano que saca fichas** | **SELECT** | `SELECT * FROM piezas;` |
| **La lupa** | **WHERE** | `SELECT nombre FROM piezas WHERE cantidad < 10;` |
| **El clip** | **JOIN** | `SELECT nombre, color FROM piezas JOIN cajones ON piezas.cajon = cajones.id;` |

Todo corre en tu computadora con **Python**, que trae SQLite: sin instalar nada más, sin internet y sin cuentas. Los
pasos, uno por línea, están en [`comandos.md`](comandos.md).

## Lo que necesitas

- **Python 3** instalado. Revisa con `python --version` (en Mac y Linux puede llamarse `python3`).
- Una carpeta con [`fichero.sql`](fichero.sql), [`consultas.sql`](consultas.sql), [`fichas.py`](fichas.py) y
  [`comprobar.py`](comprobar.py).

## El fichero, en corto

```bash
python fichas.py
```

Arma las dos cajas de fichas en memoria (cada corrida empieza igual y no deja archivos) y corre las cuatro consultas de
`consultas.sql`. Cada fila sale en un renglón, con las columnas separadas por `|`:

```text
== INSERT INTO piezas VALUES (3, 'Motor', 6, 2); ==
Error: UNIQUE constraint failed: piezas.id
== SELECT * FROM piezas; ==
1|LED|40|1
2|Resistencia|120|1
3|Servo|4|2
4|Botón|25|1
5|ESP32|2|2
== SELECT nombre FROM piezas WHERE cantidad < 10; ==
Servo
ESP32
== SELECT nombre, color FROM piezas JOIN cajones ON piezas.cajon = cajones.id; ==
LED|Rojo
Resistencia|Rojo
Servo|Azul
Botón|Rojo
ESP32|Azul
```

Antes de todo eso, el primer renglón dice qué versión de SQLite trae tu Python. ¿Quieres revisar que todo salió
bien? `python comprobar.py` termina con `OK: el sello, SELECT, WHERE y JOIN dieron lo esperado.`

## Cómo funciona cada pieza

**Tabla.** Una caja de fichas con un nombre. `CREATE TABLE piezas (...)` dice qué datos lleva cada ficha: `id`,
`nombre`, `cantidad` y `cajon`.

**Fila.** Cada ficha. `INSERT INTO piezas VALUES (3, 'Servo', 4, 2);` mete una ficha nueva en la caja.

**Llave primaria.** El sello. `id INTEGER PRIMARY KEY` hace que cada ficha tenga un número propio. Si intentas meter
otra ficha con el sello 3, SQLite la rechaza: `UNIQUE constraint failed: piezas.id` («falló la regla de valor único
en `piezas.id`»). La documentación de SQLite lo llama una violación de restricción.

**SELECT.** La mano que saca fichas. `SELECT * FROM piezas;` saca todas, con todas sus columnas (el `*` es «todas»).
`SELECT nombre FROM piezas;` saca solo el nombre de cada una.

**WHERE.** La lupa. `WHERE cantidad < 10` deja pasar solo las fichas que cumplen: aquí, las piezas de las que quedan
menos de diez (Servo y ESP32).

**JOIN.** El clip. Cada pieza guarda el número de su cajón (`cajon`), y la caja `cajones` dice de qué color es cada
uno. `JOIN cajones ON piezas.cajon = cajones.id` engancha cada ficha de pieza con la ficha de su cajón.

## Juega con él

Abre `consultas.sql` y prueba (guarda y vuelve a correr `python fichas.py`):

- cambia `cantidad < 10` por `cantidad > 30`;
- cambia el `3` del `INSERT` por un `6`: esta vez el sello es nuevo y no hay error (agrega después
  `SELECT * FROM piezas;` para ver la ficha nueva);
- agrega `WHERE color = 'Azul'` al final del JOIN, antes del `;`.

`comprobar.py` revisa las consultas originales: si cambiaste `consultas.sql`, te avisará; regrésalo como estaba.

## Para tomar en cuenta

- **Sin `ORDER BY`, no pidas un orden:** si quieres las fichas en un orden fijo, agrega `ORDER BY nombre` (o la columna
  que quieras) antes del `;`.
- **`:memory:`** crea una base que vive solo mientras corre el programa. Para guardarla en un archivo, cambia
  `":memory:"` por `"taller.db"` en `fichas.py`.
- **Si sale `ModuleNotFoundError: No module named '_sqlite3'`**, tu Python vino sin SQLite (pasa en algunas
  distribuciones de Linux, donde va en un paquete aparte). El Python de python.org lo trae.
- Si `python` no existe en tu terminal, prueba `python3` (Mac y Linux) o `py` (Windows).
- ¿Ya usaste SQL? Cuéntanos en los comentarios del video.

---
Datos verificados el 23 de diciembre de 2026 en la documentación oficial de SQLite (sqlite.org, versión 3.55.0) y de
Python (docs.python.org, versión 3.15.3). Ayemi no tiene relación con el proyecto SQLite ni con la Python Software
Foundation. Guía: CC BY-SA 4.0.
