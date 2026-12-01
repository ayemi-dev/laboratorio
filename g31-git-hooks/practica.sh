#!/usr/bin/env bash
# Arma el repositorio de práctica del video «Git: un gancho que frena tus claves antes del commit» en ./practica-hook
# Úsalo en Git Bash (Windows) o en la Terminal (Mac y Linux):  bash practica.sh
# Un commit con app.js y, sin guardar todavía, un .env con una clave FALSA (dice EJEMPLO y FALSA: no da acceso a nada).
# No toca tu configuración global: el autor de práctica («Práctica») queda solo en este repositorio.
# La fecha del commit es fija: así el hash sale igual que en el video.
set -e

if [ -e practica-hook ]; then
  echo "Ya existe la carpeta practica-hook. Bórrala o corre el script en otra carpeta."
  exit 1
fi

mkdir practica-hook
cd practica-hook
git init -q -b main
git config core.autocrlf false
git config user.name "Práctica"
git config user.email "practica@ayemi.invalid"

printf 'console.log("hola");\n' > app.js
git add app.js
GIT_AUTHOR_DATE="2026-11-01T09:00:00-06:00" GIT_COMMITTER_DATE="2026-11-01T09:00:00-06:00" git commit -q -m "Primera versión"

# El accidente que viene: un .env con una clave FALSA, todavía fuera del repositorio
printf '# clave FALSA de ejemplo\nAWS_ACCESS_KEY_ID=AKIAEJEMPLOFALSA2345\n' > .env # gitleaks:allow

echo "Listo: practica-hook con una clave FALSA en .env"
