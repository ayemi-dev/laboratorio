#!/usr/bin/env bash
# Arma las carpetas de práctica del quiz de terminal (X6).
# Uso, en Git Bash, desde la carpeta donde quieras practicar:
#   bash practica.sh
set -euo pipefail

if [ -e practica-quiz ]; then
  echo "Ya existe practica-quiz: bórrala o usa otra carpeta." >&2
  exit 1
fi

mkdir -p practica-quiz/fotos practica-quiz/proyecto
echo "playa" > practica-quiz/fotos/vacaciones.txt
echo "# Mi proyecto" > practica-quiz/proyecto/LEEME.md

echo "Listo: practica-quiz con las carpetas fotos y proyecto"
echo "Sigue con: cd practica-quiz"
