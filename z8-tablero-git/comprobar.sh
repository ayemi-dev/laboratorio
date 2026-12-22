#!/usr/bin/env bash
# Git: el juego de mesa. Recorre el tablero en un remoto de práctica en tu disco:
# las tres escaleras (commit pequeño, rama nueva, pull antes de push), un push sin pull
# que Git rechaza y el tobogán de push --force, que aquí se deshace porque es de práctica.
# Sin internet ni cuentas. Se corre desde una carpeta vacía: bash comprobar.sh
set -euo pipefail

carpeta="practica-tablero"
if [ -e "$carpeta" ]; then
  echo "Ya existe $carpeta/: bórrala o corre esto en otra carpeta." >&2
  exit 1
fi
mkdir "$carpeta"
cd "$carpeta"
raiz="$(pwd)"

falla() { echo "FALLA: $1" >&2; exit 1; }
remoto() { git -C "$raiz/origen.git" log --format=%s main; }

# El tablero: un remoto de práctica y dos fichas (dos copias del mismo proyecto).
git init -q --bare -b main origen.git
git init -q -b main azul
cd "$raiz/azul"
git config user.name "Ficha azul"
git config user.email "azul@ejemplo.invalid"
git remote add origin "$raiz/origen.git"
printf 'Inicio\nTablero\n' > menu.txt
git add menu.txt
git commit -q -m "Agrega el menú"
git push -q -u origin main
cd "$raiz"
git clone -q origen.git roja
git -C roja config user.name "Ficha roja"
git -C roja config user.email "roja@ejemplo.invalid"
echo "Salida: un remoto de práctica y dos fichas, azul y roja."

# Escaleras (ficha azul): rama nueva, commit pequeño, pull antes de push.
cd "$raiz/azul"
git switch -q -c menu
printf 'Inicio\nTablero\nAyuda\n' > menu.txt
git add menu.txt
git commit -q -m "Agrega Ayuda al menú"
git switch -q main
git pull -q
git merge -q menu
git push -q origin main
remoto | grep -qx "Agrega Ayuda al menú" || falla "el remoto no recibió el commit de la rama"
echo "Escaleras: rama nueva, commit pequeño y pull antes de push."

# Sin pull (ficha roja, con una copia vieja): Git rechaza el push.
cd "$raiz/roja"
printf 'Reglas del juego\n' > reglas.txt
git add reglas.txt
git commit -q -m "Agrega las reglas"
if git push -q origin main 2>/dev/null; then
  falla "Git aceptó un push sin pull"
fi
echo "Sin pull: Git rechaza el push porque el remoto tiene un commit que esta copia no tiene."

# Tobogán: push --force a main y el remoto pierde el commit de la ficha azul.
git push -q --force origin main
if remoto | grep -qx "Agrega Ayuda al menú"; then
  falla "el push --force no reemplazó main"
fi
echo "Tobogán: con push --force el remoto perdió «Agrega Ayuda al menú»."

# De vuelta (solo porque es práctica): la ficha azul aún tiene ese commit en su copia.
cd "$raiz/azul"
# Sin --no-fork-point, rebase descarta el commit porque origin/main ya lo tuvo (git-rebase, --fork-point).
git fetch -q
git rebase -q --no-fork-point origin/main
git push -q origin main
remoto | grep -qx "Agrega Ayuda al menú" || falla "no se recuperó el commit de la ficha azul"
remoto | grep -qx "Agrega las reglas" || falla "se perdió el commit de la ficha roja"
[ "$(remoto | wc -l | tr -d ' ')" = "3" ] || falla "main del remoto no tiene 3 commits"
[ -z "$(git status --porcelain)" ] || falla "quedaron cambios sin guardar"
echo "De vuelta: la ficha azul tenía su copia; fetch, rebase y push la recuperan."
echo "OK: main limpio, con 3 commits en el remoto."
