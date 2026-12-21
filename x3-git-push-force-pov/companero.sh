#!/usr/bin/env bash
# Simula que alguien del equipo sube un commit («Pagos») al servidor de práctica mientras tú no miras.
# Córrelo dentro de practica-viernes (la carpeta que crea practica.sh):  bash ../companero.sh
# o, si lo copiaste ahí:  bash companero.sh
# Crea practica-viernes/companero (un segundo clon) y sube «Pagos» a main en servidor.git.
# Luego, en mi-repo, git push --force-with-lease origin main se niega: el servidor ya no está donde lo viste.
set -e

if [ ! -d servidor.git ]; then
  echo "Córrelo dentro de practica-viernes (donde está servidor.git)."
  exit 1
fi
if [ -e companero ]; then
  echo "Ya existe la carpeta companero. Bórrala para volver a simularlo."
  exit 1
fi

git clone -q servidor.git companero
cd companero
git config core.autocrlf false
git config user.name "Práctica"
git config user.email "practica@ayemi.invalid"

printf '<section id="pagos"></section>\n' > pagos.html
git add -A
GIT_AUTHOR_DATE="2026-12-18T19:02:00-06:00" GIT_COMMITTER_DATE="2026-12-18T19:02:00-06:00" git commit -q -m "Pagos"
git push -q origin main

echo "Listo: alguien del equipo subió «Pagos» al servidor de práctica"
