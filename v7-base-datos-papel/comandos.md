# Comandos · Una base de datos de papel

Funciona igual en **Git Bash** o **PowerShell** (Windows) y en la **Terminal** de Mac y Linux. Cada comando va en su
propia línea: cópialo y pégalo tal cual. Si `python` no existe, usa `python3` (Mac y Linux) o `py` (Windows).

## 0. Revisa que tienes Python

```bash
python --version
```

Debe responder `Python 3.` y algo más. Python ya trae SQLite: no hay que instalar nada más. Entra a la carpeta donde
guardaste `fichero.sql`, `consultas.sql`, `fichas.py` y `comprobar.py`.

## 1. Arma el fichero y corre las consultas

```bash
python fichas.py
```

El primer renglón es la versión de SQLite que trae tu Python (por ejemplo, `SQLite 3.49.1`). Después, cada consulta
entre `==` y lo que respondió:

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

- **El sello:** ya hay una ficha con `id` 3, así que SQLite rechaza la nueva.
- **SELECT:** las cinco fichas de la caja `piezas`, con sus cuatro columnas separadas por `|`.
- **WHERE:** solo las que tienen menos de 10 piezas.
- **JOIN:** cada pieza con el color de su cajón.

## 2. Comprueba que todo salió bien

```bash
python comprobar.py
```

Termina con `OK: el sello, SELECT, WHERE y JOIN dieron lo esperado.` No crea ni cambia archivos.

## 3. Juega con las consultas

Abre `consultas.sql` en tu editor, cambia `cantidad < 10` por `cantidad > 30`, guarda y corre otra vez:

```bash
python fichas.py
```

Ahora la lupa deja pasar `LED` y `Resistencia`. Regresa `consultas.sql` como estaba antes de correr `comprobar.py`.
