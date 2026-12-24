#!/usr/bin/env bash
# Arma la carpeta de práctica de «¿Qué hace este comando?», la trivia de terminal (V4).
# Todo es de mentira: una tienda inventada con cuatro archivos y un repositorio de Git sin commits.
# No se conecta a internet y no toca tu configuración de Git (solo la de esta carpeta).
# Uso, en Git Bash, desde la carpeta donde quieras practicar:
#   bash practica.sh
set -euo pipefail

if [ -e practica-trivia ]; then
  echo "Ya existe practica-trivia: bórrala o usa otra carpeta." >&2
  exit 1
fi

mkdir -p practica-trivia/tienda/docs
cd practica-trivia/tienda

echo "<h1>Tienda</h1>" > index.html
echo "// PENDIENTE: botón de pagar" > app.js
echo "PENDIENTE: subir fotos" > docs/ideas.md
echo "llamar al proveedor" > notas.txt

# Repositorio de práctica: dos archivos y una carpeta listos para guardar, notas.txt sin seguimiento.
# advice.statusHints false quita los renglones de ayuda «(use "git ...")» de git status, para que quepa en pantalla;
# core.autocrlf false evita el aviso de fines de línea de Windows al hacer git add.
git init -q -b main
git config advice.statusHints false
git config core.autocrlf false
git add index.html app.js docs

echo "Listo: practica-trivia/tienda con index.html, app.js, docs/ y notas.txt"
echo "Sigue con: bash trivia.sh"
