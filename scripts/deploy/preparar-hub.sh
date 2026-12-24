#!/usr/bin/env bash
# Copia a _site/ solo los ficheros públicos del hub (calculadoras-financieras.es).
# Sin esto, "pages deploy ." publicaría CLAUDE.md, tasks.json, scripts, etc.
# Si añades un fichero público nuevo en la raíz, inclúyelo aquí.
set -euo pipefail
cd "$(dirname "$0")/../.."
rm -rf _site
mkdir _site
cp index.html 404.html aviso-legal.html privacidad.html cookies.html terminos.html \
   sobre-nosotros.html _headers ads.txt robots.txt sitemap.xml sitemap_index.xml favicon.svg og-image.jpg _site/
cp -r assets legal _site/
echo "Hub preparado: $(find _site -type f | wc -l) ficheros"
