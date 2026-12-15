#!/usr/bin/env bash
# Arma el repositorio de práctica del video «fzf: encuentra cualquier archivo con cinco letras» en ./mi-tienda
# Úsalo en Git Bash (Windows) o en la Terminal (Mac y Linux):  bash practica.sh
# Son 40 archivos de una tienda web pequeña (vacíos salvo un renglón) y un repositorio de Git sin commits.
# No toca tu configuración de Git ni nada fuera de ./mi-tienda.
set -e

if [ -e mi-tienda ]; then
  echo "Ya existe mi-tienda aquí. Corre el script en otra carpeta."
  exit 1
fi

archivos="
README.md
LICENSE
package.json
index.html
config/git.cfg
config/servidor.yml
config/base-datos.yml
config/correo.yml
docs/instalar.md
docs/contribuir.md
docs/cambios.md
docs/preguntas.md
src/main.js
src/rutas.js
src/tienda.js
src/carrito.js
src/pagos.js
src/usuarios.js
src/componentes/boton.js
src/componentes/tarjeta.js
src/componentes/menu.js
src/componentes/pie.js
src/componentes/encabezado.js
src/componentes/buscador.js
estilos/base.css
estilos/colores.css
estilos/tarjeta.css
estilos/menu.css
imagenes/logo.svg
imagenes/portada.png
imagenes/icono.png
pruebas/carrito.test.js
pruebas/pagos.test.js
pruebas/rutas.test.js
scripts/compilar.sh
scripts/desplegar.sh
scripts/respaldar.sh
datos/productos.json
datos/categorias.json
notas/pendientes.txt
"

mkdir mi-tienda
cd mi-tienda
git init -q -b main

for archivo in $archivos; do
  mkdir -p "$(dirname "$archivo")"
  printf 'Archivo de práctica: %s\n' "$archivo" > "$archivo"
done

echo "Listo: mi-tienda con 40 archivos"
