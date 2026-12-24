#!/usr/bin/env bash
# «¿Qué hace este comando?»: la trivia de terminal del video V4, para jugarla en tu Git Bash.
# Cinco preguntas; contestas con 1, 2, 3 o 4 y, al revelar, el comando se corre DE VERDAD
# en la carpeta de práctica y ves su salida real. Lleva tu racha.
# Uso, en Git Bash, desde la carpeta donde corriste practica.sh:
#   bash trivia.sh               juega
#   bash trivia.sh --respuestas  sin preguntas: corre los cinco comandos y muestra su salida
set -uo pipefail

tienda="$(pwd)/practica-trivia/tienda"
if [ ! -d "$tienda/.git" ]; then
  echo "No encuentro practica-trivia/tienda. Primero corre: bash practica.sh" >&2
  exit 1
fi

comandos=(
  "ls -la"
  "cd .."
  "git status"
  "mkdir -p src/ui/botones"
  "grep -r PENDIENTE ."
)
opciones=(
  "Borra todo|Lista hasta lo oculto|Abre una carpeta|Busca un texto"
  "Vuelve a la anterior|Va a tu inicio|Sube una carpeta|Borra dos carpetas"
  "Muestra qué cambió|Guarda tus cambios|Sube tus cambios|Crea un repositorio"
  "Carpeta privada|Pide permiso|Borra si ya existe|Crea toda la ruta"
  "Reemplaza el texto|Busca en todas las carpetas|Repite la búsqueda|Busca al revés"
)
correctas=(2 3 1 4 2)
# Lo que se corre para revelar cada respuesta (un comando por renglón), dentro de la tienda.
revelar=(
  "ls -la"
  $'pwd\ncd ..\npwd'
  "git status"
  $'mkdir -p src/ui/botones\nfind src'
  "grep -r PENDIENTE ."
)
explicaciones=(
  "-l es la lista larga (permisos, tamaño y fecha) y -a no esconde lo que empieza con punto, como .git."
  ".. es la carpeta de arriba: cd .. sube un nivel. (La anterior era cd -, del quiz de terminal.)"
  "Te dice qué está listo para guardarse y qué archivos Git todavía no sigue. No guarda ni sube nada."
  "-p crea las carpetas de en medio que falten, y no se queja si ya existen. Sin -p, falla."
  "-r busca dentro de cada carpeta, y de las carpetas de adentro, renglón por renglón."
)

correr() {
  # Muestra cada comando con «$ » y lo corre de verdad en la tienda (en una subshell: tu terminal no se mueve).
  (
    cd "$tienda" || exit 1
    while IFS= read -r linea; do
      printf '$ %s\n' "$linea"
      eval "$linea" 2>&1
    done <<< "$1"
  )
}

if [ "${1:-}" = "--respuestas" ]; then
  for i in "${!comandos[@]}"; do
    echo "== Pregunta $((i + 1)): ${comandos[$i]} =="
    correr "${revelar[$i]}"
    echo
  done
  exit 0
fi

racha=0
mejor=0
for i in "${!comandos[@]}"; do
  echo
  echo "Pregunta $((i + 1)) de 5 · ¿Qué hace este comando?"
  echo
  echo "    ${comandos[$i]}"
  echo
  IFS='|' read -r -a ops <<< "${opciones[$i]}"
  for j in 0 1 2 3; do
    echo "  $((j + 1)). ${ops[$j]}"
  done
  echo
  respuesta=""
  while [[ ! "$respuesta" =~ ^[1-4]$ ]]; do
    read -r -p "Tu respuesta (1 a 4): " respuesta || exit 0
  done
  if [ "$respuesta" -eq "${correctas[$i]}" ]; then
    racha=$((racha + 1))
    echo "¡Correcto! Racha: $racha"
  else
    racha=0
    echo "No. Era la ${correctas[$i]}: ${ops[$((correctas[$i] - 1))]}. Racha: 0"
  fi
  [ "$racha" -gt "$mejor" ] && mejor=$racha
  echo "${explicaciones[$i]}"
  echo
  echo "Así se ve de verdad:"
  correr "${revelar[$i]}"
done

echo
echo "Tu mejor racha: $mejor de 5. ¿Cuántas acertaste? Cuéntalo en los comentarios con RACHA."
