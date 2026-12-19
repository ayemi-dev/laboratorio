# find y xargs: borra los .log gigantes de un golpe · los comandos del video

| Comando | Qué hace |
|---|---|
| `bash practica.sh` | Arma `mi-api/`: unos 120 MB de datos falsos en un repositorio de Git vacío |
| `cd mi-api` | Entra al repositorio de práctica |
| `du -sh .` | Muestra cuánto pesa la carpeta (`-s`: solo el total; `-h`: en K, M o G) |
| `find . -name '*.log' -size +1M \| wc -l` | Cuenta los `.log` de más de 1 MB |
| `find . -name '*.log' -size +1M -print0 \|` y `xargs -0 -n 1 echo rm` | En seco: imprime cada `rm` sin borrar nada |
| `find . -name '*.log' -size +1M -print0 \|` y `xargs -0 -n 1 rm` | Los borra |

En Windows, usa **Git Bash**: el `find` de PowerShell y de `cmd` es otro programa. Comprueba que tienes el bueno:

```bash
type find
```

Debe decir `find is /usr/bin/find`.

## El comando por partes

```bash
find . -name '*.log' -size +1M -print0 |
xargs -0 -n 1 rm
```

| Parte | Qué hace |
|---|---|
| `find .` | Busca en la carpeta donde estás y en todas las de adentro |
| `-name '*.log'` | Solo los archivos cuyo nombre termina en `.log`. Las comillas evitan que Bash cambie el `*` antes de tiempo |
| `-size +1M` | Solo los de más de 1 MB (`M` es un mebibyte: 1 048 576 bytes; `+` es «más de») |
| `-print0` | Separa cada nombre con un carácter nulo en vez de un salto de línea |
| `\|` | Pasa la lista al comando siguiente. Si el renglón termina en `\|`, Bash espera el resto en el renglón de abajo |
| `xargs -0` | Lee los nombres separados por ese carácter nulo y se los pasa al comando |
| `-n 1` | Un archivo por cada `rm` (con `echo`, uno por renglón) |
| `rm` | Borra cada archivo. Con `echo rm`, solo lo imprime |

## Por qué `-print0` y `-0`

El repositorio trae `pruebas/salida de pruebas.log`, con espacios. Sin `-print0` y `-0`, `xargs` corta los nombres en
cada espacio y recibe tres nombres: `./pruebas/salida`, `de` y `pruebas.log`. Compruébalo en seco, sin borrar nada:

```bash
find . -name '*.log' -size +1M | xargs -n 1 echo rm
```

Con `-print0` y `-0` el nombre llega entero.

## Avisos

- **Borrar no se deshace.** `rm` no manda nada a la papelera. Su manual dice: «If you use rm to remove a file, it
  might be possible to recover some of its contents, given sufficient expertise and/or time.» No cuentes con eso:
  prueba siempre en seco primero.
- **El tamaño se redondea hacia arriba.** `-size +1M` deja fuera un archivo de 900 KB (cuenta como 1 MB, y no es «más
  de 1»). Y `-size -1M` solo encuentra archivos vacíos. Para afinar, usa bytes: `-size +1048576c`.
- **Si no hay nada que borrar**, `xargs` igual corre `rm` una vez sin archivos y `rm` se queja. Con `xargs -r` no lo
  corre:

  ```bash
  find . -name '*.log' -size +1M -print0 |
  xargs -0 -r -n 1 rm
  ```

- **Otras formas de revisar:** `xargs -p` te pregunta antes de cada `rm` (contesta `y` o `n`) y `xargs -t` imprime
  cada comando antes de correrlo.
- **Sin `-n 1`** es un solo `rm` con todos los archivos juntos; da lo mismo, pero en seco `echo` los imprime en un solo
  renglón larguísimo.
- **`find -delete`** también borra, sin `xargs`, pero va siempre al final: `-delete` antes de `-name` borra todo lo
  que encuentra.
- **Córrelo en la carpeta correcta.** `find .` empieza donde estás. Antes de borrar, `pwd` te dice dónde.

## Practica en cinco minutos

En Git Bash, la Terminal de Mac o Linux, en una carpeta de práctica vacía. Descarga [`practica.sh`](practica.sh) en
esa carpeta y córrelo:

```bash
bash practica.sh
cd mi-api
du -sh .
```

¿Cuántos `.log` crees que pesan más de 1 MB? Cuéntalos:

```bash
find . -name '*.log' -size +1M | wc -l
```

Prueba en seco:

```bash
find . -name '*.log' -size +1M -print0 |
xargs -0 -n 1 echo rm
```

Si la lista está bien, bórralos y mide otra vez:

```bash
find . -name '*.log' -size +1M -print0 |
xargs -0 -n 1 rm
du -sh .
```

Comprueba que los chicos siguen ahí:

```bash
find . -name '*.log' | wc -l
```

Ahora mira un proyecto tuyo **solo en seco**: ¿qué carpeta limpiarías primero?
