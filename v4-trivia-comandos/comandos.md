# Comandos de «¿Qué hace este comando? Trivia de terminal»

Todo en **Git Bash** (en Linux o Mac, en tu terminal de siempre). Los comandos van uno por renglón: cópialos tal cual.

## 0. Prepara la práctica

Desde la carpeta donde guardaste `practica.sh` y `trivia.sh`:

```bash
bash practica.sh
```

Debe decir «Listo: practica-trivia/tienda con index.html, app.js, docs/ y notas.txt». Queda una tienda de mentira:

- `index.html`, `app.js` (con el renglón `// PENDIENTE: botón de pagar`) y `docs/ideas.md` (con `PENDIENTE: subir
  fotos`), los tres listos para guardarse en Git;
- `notas.txt`, que Git todavía no sigue;
- `.git`, la carpeta oculta del repositorio (sin commits). `practica.sh` solo cambia la configuración **de esa carpeta**
  para que `git status` no imprima sus renglones de ayuda.

## 1. Juega la trivia

```bash
bash trivia.sh
```

Contesta cada pregunta con 1, 2, 3 o 4 y Enter. Al revelar, `trivia.sh` corre el comando **de verdad** dentro de
`practica-trivia/tienda` y te muestra su salida. Al final te dice tu mejor racha.

Para ver solo las respuestas, sin preguntas:

```bash
bash trivia.sh --respuestas
```

## 2. Ahora, uno por uno

Entra a la tienda:

```bash
cd practica-trivia/tienda
```

### `ls -la`: todo, también lo oculto

```bash
ls -la
```

Verás algo como (tu usuario, tu fecha y tu hora):

```text
total 5
drwxr-xr-x 1 usuario 197121  0 Dec 23 20:10 .
drwxr-xr-x 1 usuario 197121  0 Dec 23 20:10 ..
drwxr-xr-x 1 usuario 197121  0 Dec 23 20:10 .git
-rw-r--r-- 1 usuario 197121 30 Dec 23 20:10 app.js
drwxr-xr-x 1 usuario 197121  0 Dec 23 20:10 docs
-rw-r--r-- 1 usuario 197121 16 Dec 23 20:10 index.html
-rw-r--r-- 1 usuario 197121 20 Dec 23 20:10 notas.txt
```

- `-a` (*all*) no esconde lo que empieza con punto: por eso aparecen `.git`, `.` (esta carpeta) y `..` (la de arriba).
  Sin `-a`, `ls` no los muestra.
- `-l` es la lista larga: el primer renglón dice si es carpeta (`d`) o archivo (`-`) y sus permisos; luego el dueño, el
  tamaño en bytes, la fecha y el nombre.

### `cd ..`: sube una carpeta

```bash
pwd
cd ..
pwd
```

`pwd` escribe dónde estás. Verás que la segunda ruta es la primera **sin** `/tienda` al final: `..` es la carpeta de
arriba. `cd ..` no imprime nada; por eso se acompaña de `pwd`. Regresa con:

```bash
cd tienda
```

- `cd -` te regresa a la carpeta **anterior** (la del quiz de terminal) y `cd` solo, a tu carpeta de inicio.

### `git status`: qué cambió

```bash
git status
```

Verás:

```text
On branch main

No commits yet

Changes to be committed:
	new file:   app.js
	new file:   docs/ideas.md
	new file:   index.html

Untracked files:
	notas.txt
```

- «Changes to be committed» = lo que está listo para guardarse (lo agregó `practica.sh` con `git add`).
- «Untracked files» = archivos que Git todavía no sigue.
- `git status` **solo mira**: no guarda (`git commit`) ni sube nada (`git push`).

### `mkdir -p`: toda la ruta de un jalón

Primero, sin `-p`:

```bash
mkdir otra/ruta
```

Falla («No such file or directory»), porque `otra` no existe. Ahora con `-p`:

```bash
mkdir -p src/ui/botones
find src
```

Verás:

```text
src
src/ui
src/ui/botones
```

- `-p` (*parents*) crea las carpetas de en medio que falten.
- Córrelo otra vez: con `-p` no se queja si la carpeta ya existe.

### `grep -r`: busca en todas las carpetas

```bash
grep -r PENDIENTE .
```

Verás:

```text
./app.js:// PENDIENTE: botón de pagar
./docs/ideas.md:PENDIENTE: subir fotos
```

- `-r` (*recursive*) entra a cada carpeta y a las de adentro; `.` es «desde aquí».
- Cada renglón dice **en qué archivo** está, dos puntos y el renglón que coincide. El de `docs/ideas.md` estaba una
  carpeta más adentro.

## Práctica de cinco minutos

1. Corre `bash practica.sh` y juega `bash trivia.sh`. Anota tu racha.
2. Entra con `cd practica-trivia/tienda` y corre `ls` sin `-a`: ¿qué desapareció? (respuesta: `.`, `..` y `.git`).
3. Crea `notas2.txt` con `echo hola > notas2.txt` y corre `git status`: ¿en qué lista aparece? (respuesta: en
   «Untracked files»).
4. Corre `mkdir -p src/ui/botones` dos veces: la segunda no dice nada.
5. Busca otra palabra en todas las carpetas: `grep -r Tienda .` (respuesta: `./index.html:<h1>Tienda</h1>`).

Para borrar la práctica: sal de la carpeta (`cd` hasta quedar fuera de `practica-trivia`) y `rm -rf practica-trivia`
(la `f` hace falta porque `.git` trae archivos de solo lectura).

## Fuentes

- `ls(1)`, `mkdir(1)` y `pwd(1)` de GNU coreutils y `grep(1)` de GNU grep (páginas de manual oficiales en man7.org).
- Manual de referencia de GNU Bash, «Bourne Shell Builtins» (`cd`):
  https://www.gnu.org/software/bash/manual/html_node/Bourne-Shell-Builtins.html
- Documentación de Git: https://git-scm.com/docs/git-status, https://git-scm.com/docs/git-init y
  https://git-scm.com/docs/git-config (`advice.statusHints`).
- Git para Windows: https://gitforwindows.org/

Verificado el 23 de diciembre de 2026.
