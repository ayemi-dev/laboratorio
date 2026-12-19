#!/usr/bin/env bash
# Arma el repositorio de práctica del video «find y xargs: borra los .log gigantes de un golpe» en ./mi-api
# Úsalo en Git Bash (Windows) o en la Terminal (Mac y Linux):  bash practica.sh
# Son unos 120 MB de datos falsos: registros (.log) grandes y chicos, un CSV de ejemplo y el código de una API
# pequeña, en un repositorio de Git sin commits. No toca tu configuración de Git ni nada fuera de ./mi-api.
set -e

if [ -e mi-api ]; then
  echo "Ya existe mi-api aquí. Corre el script en otra carpeta."
  exit 1
fi

MB=1048576
KB=1024

# llenar <archivo> <bytes> <renglón>: repite el renglón hasta el tamaño exacto
llenar() {
  mkdir -p "$(dirname "$1")"
  yes "$3" | head -c "$2" > "$1"
}

mkdir mi-api
cd mi-api
git init -q

# Registros grandes (más de 1 MB): los que ocupan casi todo
llenar "logs/servidor.log"              $((37 * MB)) "2026-12-01 10:00:00 INFO peticion atendida en 12 ms"
llenar "logs/errores.log"               $((24 * MB)) "2026-12-01 10:00:01 ERROR tiempo de espera agotado"
llenar "logs/accesos.log"               $((18 * MB)) "2026-12-01 10:00:02 GET /api/productos 200"
llenar "pruebas/salida de pruebas.log"  $((14 * MB)) "prueba carrito: correcta"
llenar "tmp/depuracion.log"             $((11 * MB)) "depuracion: variable total = 0"
llenar "tmp/compilacion.log"            $((8 * MB))  "compilando src/main.js"
llenar "scripts/respaldo.log"           $((5 * MB))  "respaldo de prueba terminado"

# Registros chicos (1 MB o menos): se quedan
llenar "logs/arranque.log"              $((900 * KB)) "2026-12-01 09:59:59 INFO servidor listo"
for dia in $(seq -w 1 20); do
  llenar "logs/dias/2026-12-$dia.log"   $((40 * KB))  "2026-12-$dia resumen del dia: sin novedades"
done

# Un archivo grande que no es .log: se queda
llenar "datos/clientes-falsos.csv"      $((1150 * KB)) "cliente-0001,ciudad-de-prueba,activo"

# El código de la API (chico)
for archivo in README.md package.json src/main.js src/rutas.js src/productos.js src/carrito.js \
               pruebas/carrito.test.js scripts/respaldar.sh config/servidor.yml; do
  mkdir -p "$(dirname "$archivo")"
  echo "// $archivo: archivo de práctica" > "$archivo"
done

echo "Listo: mi-api con $(find . -type f -not -path './.git/*' | wc -l | tr -d ' ') archivos"
