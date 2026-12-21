#!/usr/bin/env bash
# Arma la práctica del video «Git es un videojuego» en ./practica-juego
# Úsalo en Git Bash (Windows) o en la Terminal (Mac y Linux):  bash practica.sh
# Crea dos cosas, sin internet y sin cuentas:
#   practica-juego/castillo.git  el «castillo»: un repositorio remoto de práctica (vacío, en tu disco)
#   practica-juego/mi-juego      tu repositorio, con nivel.txt listo para su primer commit
# Luego, en comandos.md: commit (bandera), switch -c (el camino se divide), merge (los caminos
# se juntan), el conflicto (el jefe final) y push (subir al castillo).
# No toca tu configuración global: el autor de práctica («Jugador») queda solo en este repositorio.
set -e

if [ -e practica-juego ]; then
  echo "Ya existe la carpeta practica-juego. Bórrala o corre el script en otra carpeta."
  exit 1
fi

mkdir practica-juego
cd practica-juego

# El castillo: un repositorio vacío, sin carpeta de trabajo, que hace de remoto
git init -q --bare -b main castillo.git

git init -q -b main mi-juego
cd mi-juego
git config core.autocrlf false
# Autor de práctica solo en este repositorio
git config user.name "Jugador"
git config user.email "jugador@ayemi.invalid"
# Marcas de conflicto de dos lados (las del video), aunque tu configuración global use otro estilo
git config merge.conflictStyle merge
git remote add origin ../castillo.git

printf 'nivel: 1\nvidas: 3\nsalto: normal\n' > nivel.txt

echo "Listo: practica-juego/mi-juego tiene nivel.txt sin guardar y el castillo está vacío"
