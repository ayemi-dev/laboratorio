#!/usr/bin/env bash
# Arma el repositorio de práctica del video «git worktree: dos ramas a la vez, sin stash» en ./mi-pagina
# Úsalo en Git Bash (Windows) o en la Terminal (Mac y Linux):  bash practica.sh
# Es el caso del video de git stash: estás en la rama nueva-portada con un cambio a medias (sin commit)
# y te piden un arreglo urgente en main. Esta vez lo arreglas en otra carpeta con git worktree.
# No toca tu configuración global: el autor de práctica («Práctica») queda solo en este repositorio.
# Las fechas de los commits son fijas: así los hashes salen iguales que en el video.
set -e

if [ -e mi-pagina ] || [ -e arreglo ]; then
  echo "Ya existe mi-pagina o arreglo aquí. Corre el script en otra carpeta."
  exit 1
fi

# guardar FECHA MENSAJE: guarda todo lo cambiado en un commit con autor y fecha de práctica
guardar() {
  git add -A
  GIT_AUTHOR_DATE="$1" GIT_COMMITTER_DATE="$1" git commit -q -m "$2"
}

mkdir mi-pagina
cd mi-pagina
git init -q -b main
git config core.autocrlf false
# Autor de práctica solo en este repositorio (las carpetas de git worktree lo comparten)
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

# El trabajo a medias: un cambio sin commit
printf '<p>Contacto</p>\n' >> index.html

echo "Listo: mi-pagina con trabajo a medias"
