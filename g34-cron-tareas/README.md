# La terminal, nivel 9: un respaldo que se hace solo cada noche

Video de la serie **Herramientas de desarrollador** del Laboratorio Ayemi y novena parte de la terminal. Continúa [tuberías, redirecciones y tu primer script](../g9-terminal-scripts/): allí el script lo corrías tú; aquí lo corre una **tarea programada**, sola, cada noche a las 2:00. En Linux con **cron** (`crontab`); en Windows con el **Programador de tareas** (`schtasks`).

- Una línea de cron tiene **cinco campos de hora** (minuto, hora, día del mes, mes y día de la semana) y después el **comando**. `0 2 * * *` es minuto 0, hora 2, todos los días.
- El comando de la tarea entra a tu carpeta personal (`cd` sin nada más) y comprime la carpeta `mi-pagina` en `copia.tgz`. Cada noche reemplaza la copia de la noche anterior.
- `crontab tarea.txt` instala la tarea y `crontab -l` te la muestra. **Ojo:** instalar desde un archivo **reemplaza** las tareas que ya tenías (en [`comandos.md`](comandos.md) está cómo agregarla con `crontab -e`).
- La computadora tiene que estar **encendida** a esa hora.

## El archivo de la tarea

[`tarea.txt`](tarea.txt) (1 renglón): `0 2 * * * cd; tar -czf copia.tgz mi-pagina`. Cambia `mi-pagina` por tu carpeta (dentro de tu carpeta personal) y la hora si quieres otra.

## Los comandos del video (Linux)

| Comando | Qué hace |
|---|---|
| `cat tarea.txt` | Muestra la línea de la tarea |
| `crontab tarea.txt` | La instala (reemplaza tu lista de tareas) |
| `crontab -l` | Muestra tus tareas instaladas |
| `ls` | Al día siguiente: ahí está `copia.tgz` |
| `tar -tzf copia.tgz` | Lista lo que tiene la copia |
| `date -r copia.tgz +%H:%M` | La hora en que se creó la copia |

## En Windows

El mismo respaldo con el Programador de tareas (Símbolo del sistema o PowerShell), un comando por línea:

```text
schtasks /create /tn Respaldo /sc daily /st 02:00 /tr "robocopy C:\proyectos\mi-pagina C:\respaldos\mi-pagina /e"
schtasks /run /tn Respaldo
schtasks /query /tn Respaldo
schtasks /delete /tn Respaldo
```

Cambia las dos rutas por las tuyas. La guía completa, paso por paso y con lo que debe salir, está en [`comandos.md`](comandos.md).

## Programas y sitios

| Recurso | Enlace |
|---|---|
| `crontab` (POSIX: los cinco campos, `-l`, `-e`) | https://pubs.opengroup.org/onlinepubs/9799919799/utilities/crontab.html |
| `cd` (POSIX: sin carpeta, va a `HOME`) | https://pubs.opengroup.org/onlinepubs/9799919799/utilities/cd.html |
| BusyBox (`crond`, `crontab`, `tar`, `date -r`) | https://busybox.net/downloads/BusyBox.html |
| Programador de tareas | https://learn.microsoft.com/es-es/windows/win32/taskschd/task-scheduler-start-page |
| `schtasks create` | https://learn.microsoft.com/es-es/windows-server/administration/windows-commands/schtasks-create |
| `schtasks run` | https://learn.microsoft.com/es-es/windows-server/administration/windows-commands/schtasks-run |
| `schtasks query` | https://learn.microsoft.com/es-es/windows-server/administration/windows-commands/schtasks-query |
| `schtasks delete` | https://learn.microsoft.com/es-es/windows-server/administration/windows-commands/schtasks-delete |
| `robocopy` | https://learn.microsoft.com/es-es/windows-server/administration/windows-commands/robocopy |
| Video de origen: tu primer script | [`g9-terminal-scripts/`](../g9-terminal-scripts/) |

Datos verificados el 1 de diciembre de 2026. Ayemi no tiene relación con The Open Group, el proyecto BusyBox ni Microsoft.

---
Guía: CC BY-SA 4.0 · Código: MIT · ¿Necesitas algo más específico? Lo construimos: https://ayemi.org/enlaces
