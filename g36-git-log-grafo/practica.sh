#!/usr/bin/env bash
# Arma el repositorio de práctica del video «Tu historial de Git como mapa de metro» en ./mi-pagina
# Úsalo en Git Bash (Windows) o en la Terminal (Mac y Linux):  bash practica.sh
# Es el caso de los videos de ramas y de git worktree: la página mi-pagina, la rama nueva-portada y el aviso
# corregido en main, más dos ramas: contacto (ya unida) y horario (sin unir).
# No toca tu configuración global: el autor de práctica («Práctica») queda solo en este repositorio.
# Las fechas de los commits son fijas: así los hashes salen iguales que en el video.
set -e

if [ -e mi-pagina ]; then
  echo "Ya existe mi-pagina aquí. Corre el script en otra carpeta."
  exit 1
fi

# guardar FECHA MENSAJE: guarda todo lo cambiado en un commit con autor y fecha de práctica
guardar() {
  git add -A
  GIT_AUTHOR_DATE="$1" GIT_COMMITTER_DATE="$1" git commit -q -m "$2"
}

# unir FECHA RAMA: une la rama a la actual con un commit de unión (--no-ff), para que se vea en el grafo
unir() {
  GIT_AUTHOR_DATE="$1" GIT_COMMITTER_DATE="$1" git merge -q --no-ff -m "Une $2" "$2"
}

mkdir mi-pagina
cd mi-pagina
git init -q -b main
git config core.autocrlf false
# Autor de práctica solo en este repositorio
git config user.name "Práctica"
git config user.email "practica@ayemi.invalid"

printf '<h1>Hola</h1>\n' > index.html
guardar "2026-11-01T09:00:00-06:00" "Primera versión"

printf 'Cerrado hoy\n' > aviso.txt
guardar "2026-11-02T09:00:00-06:00" "Agrega el aviso"

# La rama del video de ramas, con su portada nueva
git switch -q -c nueva-portada
printf '<h1>Bienvenidos</h1>\n' > index.html
guardar "2026-11-03T09:00:00-06:00" "Nueva portada"

# Otra rama desde main, con su propio archivo
git switch -q main
git switch -q -c contacto
printf '<p>Contacto</p>\n' > contacto.html
guardar "2026-11-04T09:00:00-06:00" "Agrega contacto"

# El arreglo urgente del video de git worktree, en main
git switch -q main
printf 'Abierto hoy\n' > aviso.txt
guardar "2026-11-05T09:00:00-06:00" "Corrige el aviso"

# Las dos ramas vuelven a main
unir "2026-11-06T09:00:00-06:00" nueva-portada
unir "2026-11-07T09:00:00-06:00" contacto

# Una rama que sigue abierta (sin unir) y main que avanza
git switch -q -c horario
printf 'Horario: 9 a 18\n' > horario.txt
guardar "2026-11-08T09:00:00-06:00" "Agrega el horario"

git switch -q main
printf '<p>Galería</p>\n' > galeria.html
guardar "2026-11-09T09:00:00-06:00" "Agrega la galería"

echo "Listo: mi-pagina con cuatro ramas"
