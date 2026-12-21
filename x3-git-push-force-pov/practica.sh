#!/usr/bin/env bash
# Arma la práctica del video «POV: hiciste git push --force a main un viernes» en ./practica-viernes
# Úsalo en Git Bash (Windows) o en la Terminal (Mac y Linux):  bash practica.sh
# Crea dos cosas, sin internet y sin cuentas:
#   practica-viernes/servidor.git  un «servidor» de práctica (un repositorio vacío en tu disco)
#   practica-viernes/mi-repo       tu repositorio: tres commits en main, ya subidos al servidor
# Luego, en el video: git reset --hard HEAD~2 y git push --force origin main (el accidente),
# git reflog, git reset --hard HEAD@{1} y git push origin main (la salida); con companero.sh,
# git push --force-with-lease origin main se niega (la próxima vez que tengas que forzar).
# No toca tu configuración global: el autor de práctica («Práctica») queda solo en este repositorio.
# Las fechas de los commits son fijas: así los hashes salen iguales que en el video.
set -e

if [ -e practica-viernes ]; then
  echo "Ya existe la carpeta practica-viernes. Bórrala o corre el script en otra carpeta."
  exit 1
fi

# guardar FECHA MENSAJE: guarda todo lo cambiado en un commit con autor y fecha de práctica
guardar() {
  git add -A
  GIT_AUTHOR_DATE="$1" GIT_COMMITTER_DATE="$1" git commit -q -m "$2"
}

mkdir practica-viernes
cd practica-viernes

# El servidor de práctica: un repositorio vacío, sin carpeta de trabajo
git init -q --bare -b main servidor.git

git init -q -b main mi-repo
cd mi-repo
git config core.autocrlf false
# Autor de práctica solo en este repositorio (también firma las entradas del reflog)
git config user.name "Práctica"
git config user.email "practica@ayemi.invalid"
git remote add origin ../servidor.git

printf '<h1>Tienda de práctica</h1>\n' > index.html
guardar "2026-12-18T17:10:00-06:00" "Inicio"

printf '<form id="login"></form>\n' > login.html
guardar "2026-12-18T18:20:00-06:00" "Login"

printf '<ul id="carrito"></ul>\n' > carrito.html
guardar "2026-12-18T18:50:00-06:00" "Carrito listo"

# Sube los tres commits al servidor de práctica y deja main siguiendo a origin/main
git push -q -u origin main

echo "Listo: 3 commits en main, subidos al servidor de práctica"
