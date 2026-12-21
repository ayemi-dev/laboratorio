#!/usr/bin/env bash
# Arma el proyecto de práctica de «3 comandos que te hacen ver como hacker» (X8).
# Todo es de mentira: una tienda inventada, un historial inventado y un servidor falso
# que escribe renglones en un registro. No se conecta a internet.
# Uso, en Git Bash, desde la carpeta donde quieras practicar:
#   bash practica.sh
set -euo pipefail

if [ -e practica-hacker ]; then
  echo "Ya existe practica-hacker: bórrala o usa otra carpeta." >&2
  exit 1
fi

mkdir -p practica-hacker/tienda/src/componentes practica-hacker/tienda/src/paginas
mkdir -p practica-hacker/tienda/pruebas practica-hacker/tienda/docs practica-hacker/tienda/registros

echo "export function Boton() {}" > practica-hacker/tienda/src/componentes/Boton.jsx
echo "export function Inicio() {}" > practica-hacker/tienda/src/paginas/Inicio.jsx
echo "// pruebas del carrito" > practica-hacker/tienda/pruebas/carrito.test.js
echo "# Tienda de práctica" > practica-hacker/tienda/docs/LEEME.md
: > practica-hacker/tienda/registros/servidor.log

# Historial inventado: lo usa una terminal de práctica abierta con
#   HISTFILE=historial.txt bash --norc
# así tu historial real no se toca.
cat > practica-hacker/historial.txt <<'FIN'
git status
npm run dev
docker compose up
cd tienda
npm test
docker ps
git log --oneline
docker compose logs
ls -la
FIN

# Servidor falso: escribe un renglón por segundo en registros/servidor.log durante 60 s.
cat > practica-hacker/servidor-falso.sh <<'FIN'
#!/usr/bin/env bash
# Escribe 60 renglones inventados (uno por segundo) en tienda/registros/servidor.log y termina solo.
cd "$(dirname "$0")/tienda"
rutas=(/inicio /tienda /carrito /ayuda /tienda /inicio)
for i in $(seq 1 60); do
  ruta=${rutas[$((i % ${#rutas[@]}))]}
  estado=200
  if [ $((i % 5)) -eq 3 ]; then estado=404; fi
  if [ $((i % 11)) -eq 6 ]; then estado=500; fi
  echo "$(date +%T) GET $ruta $estado" >> registros/servidor.log
  sleep 1
done
FIN

echo "Listo: practica-hacker con tienda/, historial.txt y servidor-falso.sh"
echo "Sigue con: cd practica-hacker"
