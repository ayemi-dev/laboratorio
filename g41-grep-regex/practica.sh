#!/usr/bin/env bash
# Arma el proyecto de práctica del video «grep y una expresión regular: todos los correos en una línea» en ./mi-tienda
# Úsalo en Git Bash (Windows) o en la Terminal (Mac y Linux):  bash practica.sh
# Son cinco archivos chicos con datos falsos: correos de los dominios de ejemplo (example.com, example.org y
# example.net, reservados para documentación) y fechas inventadas. No toca nada fuera de ./mi-tienda.
set -e

if [ -e mi-tienda ]; then
  echo "Ya existe mi-tienda aquí. Corre el script en otra carpeta."
  exit 1
fi

mkdir -p mi-tienda/notas mi-tienda/src
cd mi-tienda

cat > README.md <<'FIN'
# mi-tienda
Proyecto de práctica con datos falsos.
Dudas: soporte@example.com
FIN

cat > clientes.csv <<'FIN'
id,correo,alta
c01,cli01@example.com,2026-01-15
c02,cli02@example.com,2026-02-03
c03,cli03@example.com,2026-03-21
c04,cli04@example.com,2026-05-09
c05,cli05@example.com,2026-08-30
FIN

cat > pedidos.log <<'FIN'
2026-12-01 cli02@example.com
2026-12-02 cli03@example.com ventas@example.org
2026-12-03 cli04@example.com
2026-12-04 cli05@example.com ventas@example.org
FIN

cat > notas/reunion.md <<'FIN'
# Reunión del 2026-12-05
- Avisar a cli06@example.com y cli07@example.net
- Revisar @pendientes con el equipo
- Mover la entrega al 2027/01/10
FIN

cat > src/config.js <<'FIN'
// Configuración de práctica (datos falsos)
// formato de correo: usuario@dominio
export const avisos = "avisos@example.org";
export const lanzamiento = "2027-01-10";
FIN

echo "Listo: mi-tienda con $(find . -type f | wc -l | tr -d ' ') archivos"
