# Comandos de «3 comandos que te hacen ver como hacker»

Todo en **Git Bash**. Los comandos van uno por renglón: cópialos tal cual.

## 0. Prepara la práctica

```bash
bash practica.sh
cd practica-hacker
```

Debe decir «Listo: practica-hacker con tienda/, historial.txt y servidor-falso.sh». Quedan:

- `tienda/`, un proyecto inventado con `docs`, `pruebas`, `registros` y `src` (y dentro de `src`, `componentes` y
  `paginas`);
- `historial.txt`, nueve comandos inventados;
- `servidor-falso.sh`, que escribe un renglón por segundo en `tienda/registros/servidor.log` durante 60 segundos y
  termina solo.

## 1. `history | grep`: encuentra un comando viejo

Para no mezclar la práctica con tu historial de verdad, abre una terminal de práctica que use `historial.txt`:

```bash
HISTFILE=historial.txt bash --norc
history | grep docker
```

(`--norc` hace que no lea tu `.bashrc`, por si ahí cambias `HISTFILE`; por eso el prompt se ve distinto.)

Verás algo como:

```text
    3  docker compose up
    6  docker ps
    8  docker compose logs
   10  history | grep docker
```

- `history` escribe tu historial **con el número** de cada comando; la barra `|` le pasa ese texto a `grep`, y `grep`
  deja solo los renglones que dicen `docker`.
- El último renglón es el comando que acabas de escribir: también entra al historial.
- Para volver a correr uno, escribe `!` y su número (por ejemplo, `!6`), o usa Ctrl+R como en el
  [quiz de terminal](../x6-quiz-terminal/comandos.md).

Sal de la terminal de práctica con:

```bash
exit
```

En tu terminal de siempre funciona igual con lo que tú has escrito, por ejemplo `history | grep git`.

## 2. `tail -f`: mira un archivo en vivo

Git Bash **no trae `watch`** (pruébalo: `type watch` responde `not found`). Para seguir un archivo que va creciendo,
como un registro, usa `tail -f`.

Arranca el servidor falso en segundo plano (el `&` lo deja corriendo y te devuelve la terminal):

```bash
bash servidor-falso.sh &
cd tienda/registros
tail -f servidor.log
```

Cada segundo aparece un renglón nuevo, por ejemplo:

```text
12:00:01 GET /tienda 200
12:00:02 GET /carrito 200
12:00:03 GET /ayuda 404
```

La hora es la de tu reloj; la ruta y el estado son inventados (200 = bien, 404 = no encontrado, 500 = error del
servidor). `tail -f` **no termina solo**: se queda esperando. Para salir, **Ctrl+C**.

- Sin `-f`, `tail servidor.log` solo muestra las últimas 10 líneas y termina.
- **Otra forma de hacer `watch`**, con un bucle de Bash que repite cada segundo (Ctrl+C para salir):

  ```bash
  while true; do clear; tail -n 5 servidor.log; sleep 1; done
  ```

  Es lo que haría `watch tail -n 5 servidor.log` en Linux: limpia la pantalla, muestra las 5 últimas y espera.

## 3. `find . -type d`: la estructura del proyecto

Git Bash **no trae `tree`** (`type tree` responde `not found`), pero sí `find`, de GNU findutils. Desde `registros`,
sube a `tienda` y lista sus carpetas:

```bash
cd ..
find . -type d
```

Verás algo como:

```text
.
./docs
./pruebas
./registros
./src
./src/componentes
./src/paginas
```

- `.` es la carpeta donde estás; `-type d` deja solo carpetas (*directories*), también las que están dentro de otras.
- Cada renglón es una ruta: `./src/componentes` quiere decir «la carpeta `componentes`, dentro de `src`».
- Quita `-type d` y verás también los archivos: `find .`
- Ojo: en un proyecto de verdad con Git, también saldrá `./.git` y sus carpetas internas.

## Práctica de cinco minutos

1. Corre `bash practica.sh` y entra con `cd practica-hacker`.
2. Abre la terminal de práctica con `HISTFILE=historial.txt bash --norc` y busca los comandos de `git`: ¿cuántos
   había en el historial? (respuesta: 2, `git status` y `git log --oneline`; el tercer renglón es tu propia búsqueda).
   Sal con `exit`.
3. Arranca `bash servidor-falso.sh &`, entra a `tienda/registros` y sigue el registro con `tail -f servidor.log`
   hasta ver un `500`. Sal con Ctrl+C.
4. Desde `tienda`, corre `find . -type d`: ¿qué carpetas están dentro de `src`?
5. En tu terminal de siempre, busca en tu historial real un comando que ya no recordabas: `history | grep` y una palabra.

Para borrar la práctica: sal de la carpeta (`cd` hasta quedar fuera de `practica-hacker`) y `rm -r practica-hacker`.

## Fuentes

- Manual de referencia de GNU Bash, edición 5.3: `history` en «Bash History Builtins»
  (https://www.gnu.org/software/bash/manual/html_node/Bash-History-Builtins.html) y la barra `|` en «Pipelines»
  (https://www.gnu.org/software/bash/manual/html_node/Pipelines.html); `HISTFILE` en `bash(1)`.
- `find(1)` de GNU findutils, `grep(1)` de GNU grep y `tail(1)` de GNU coreutils (páginas de manual oficiales en
  man7.org).
- Git para Windows: https://gitforwindows.org/

Verificado el 20 de diciembre de 2026.
