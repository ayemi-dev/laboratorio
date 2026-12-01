# La terminal, nivel 9 · un respaldo que se hace solo, paso por paso

Linux: en la terminal, en tu carpeta personal, donde está la carpeta que quieres respaldar (en el ejemplo, `mi-pagina`) y donde guardaste [`tarea.txt`](tarea.txt). Windows: en el Símbolo del sistema o en PowerShell (sección «En Windows»).

## Linux

### 1. Mira la tarea

```bash
cat tarea.txt
```

```text
0 2 * * * cd; tar -czf copia.tgz mi-pagina
```

- **`0 2 * * *`**: los cinco campos de hora, en orden: minuto (`0`), hora (`2`), día del mes, mes y día de la semana. El asterisco es «cualquier valor». Se lee «a las 2:00, todos los días».
- **`cd;`**: `cd` sin carpeta te lleva a tu carpeta personal (`HOME`), que cron le da a cada tarea.
- **`tar -czf copia.tgz mi-pagina`**: `-c` crea un archivo nuevo, `-z` lo comprime con gzip y `-f` le da nombre. Como se crea de nuevo, cada noche reemplaza la copia anterior.
- **Sin `%`** en la línea: en cron, `%` se convierte en salto de línea. Por eso la copia lleva un nombre fijo y no la fecha.

### 2. Instálala

```bash
crontab tarea.txt
crontab -l
```

`crontab tarea.txt` **reemplaza** tu lista de tareas por la del archivo. Si ya tenías tareas (revísalo antes con `crontab -l`), mejor agrégala a mano:

```bash
crontab -e
```

Se abre tu lista en el editor: pega la línea de `tarea.txt` al final, guarda y sal. Al salir queda instalada.

### 3. Al día siguiente

```bash
ls
tar -tzf copia.tgz
date -r copia.tgz +%H:%M
```

## Lo que debe salir

- `crontab tarea.txt` no imprime nada; `crontab -l` muestra la línea de la tarea.
- Después de las 2:00, `ls` muestra `copia.tgz` junto a `mi-pagina`; `tar -tzf copia.tgz` lista `mi-pagina/` y sus archivos; `date -r copia.tgz +%H:%M` dice `02:00`.
- Si no aparece: la computadora tiene que estar **encendida** a esa hora y el servicio de cron, corriendo.

## En Windows

Con el **Programador de tareas**: un desencadenador (cuándo: diario a las 02:00) y una acción (qué: `robocopy` copia la carpeta con sus subcarpetas, `/e`). Uno por línea:

```text
schtasks /create /tn Respaldo /sc daily /st 02:00 /tr "robocopy C:\proyectos\mi-pagina C:\respaldos\mi-pagina /e"
schtasks /run /tn Respaldo
schtasks /query /tn Respaldo
schtasks /delete /tn Respaldo
```

- **`/create`**: `/tn` es el nombre de la tarea, `/sc daily` la repite cada día, `/st 02:00` es la hora (24 horas, HH:mm) y `/tr` lo que corre. Cambia las dos rutas por las tuyas (el ejemplo las usa sin espacios a propósito).
- **`/run`**: la corre **ya**, para probarla sin esperar a la noche. No cambia su horario.
- **`/query`**: muestra la tarea y su próxima ejecución.
- **`/delete`**: la quita (pide confirmar). No borra tus archivos ni la copia.
- `robocopy` termina con el código `1` cuando copió todo bien: no es un error.

Fuentes: POSIX (The Open Group Base Specifications Issue 8, IEEE Std 1003.1-2024: `crontab` y `cd`), la documentación de BusyBox (`crond`, `crontab`, `tar`, `date`) y Microsoft Learn (Programador de tareas, `schtasks create`, `run`, `query`, `delete` y `robocopy`), consultados el 1 de diciembre de 2026.
