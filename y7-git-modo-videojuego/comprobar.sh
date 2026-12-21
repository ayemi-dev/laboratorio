#!/usr/bin/env bash
# Juega el nivel completo de comandos.md de una sola vez y comprueba cada paso.
# Úsalo en Git Bash (Windows) o en la Terminal (Mac y Linux), desde una carpeta vacía donde
# copiaste practica.sh y este archivo:  bash comprobar.sh
# Corre los mismos comandos del video, en orden, y se detiene en el primero que no da lo esperado.
# Al final dice «OK» y deja la carpeta practica-juego para que la mires.
set -e
cd "$(dirname "$0")"

falla() { echo "FALLA: $1"; exit 1; }

bash practica.sh
cd practica-juego/mi-juego

echo "== 1. commit: la bandera"
git add nivel.txt
git commit -m "Nivel 1"

echo "== 2. switch -c: el camino se divide"
git switch -c salto
printf 'nivel: 1\nvidas: 3\nsalto: doble\n' > nivel.txt
git commit -am "Salto doble"
git switch main
printf 'nivel: 1\nvidas: 3\nsalto: largo\n' > nivel.txt
git commit -am "Salto largo"

echo "== 3. merge: los caminos se juntan... y aparece el jefe"
if git merge salto; then
  falla "git merge debió terminar en conflicto"
fi
echo "--- nivel.txt con las marcas de conflicto:"
cat nivel.txt
grep -qx '<<<<<<< HEAD' nivel.txt || falla "falta la marca <<<<<<< HEAD"
grep -qx '=======' nivel.txt || falla "falta la marca ======="
grep -qx '>>>>>>> salto' nivel.txt || falla "falta la marca >>>>>>> salto"

echo "== 4. el jefe se vence editando el archivo"
printf 'nivel: 1\nvidas: 3\nsalto: doble\n' > nivel.txt
git add nivel.txt
git commit -m "Vencido"
if grep -q '^<<<<<<<\|^=======\|^>>>>>>>' nivel.txt; then
  falla "quedaron marcas de conflicto"
fi

echo "== 5. push: sube al castillo"
git push origin main

echo "--- tu historia:"
git log --oneline --graph --all
echo "--- lo que hay en el castillo:"
git --git-dir=../castillo.git log --oneline main
[ "$(git rev-parse main)" = "$(git --git-dir=../castillo.git rev-parse main)" ] || falla "el castillo no tiene tu main"
[ "$(git rev-list --count main)" = "4" ] || falla "main debía tener 4 commits (Nivel 1, Salto doble, Salto largo y Vencido)"

echo "OK: commit, switch -c, merge con conflicto, conflicto resuelto y push al castillo."
