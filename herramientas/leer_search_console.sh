#!/usr/bin/env bash
# Baja el último artefacto «search-console» (lo genera .github/workflows/search-console.yml) a /tmp/datos-sc.
# Uso: bash herramientas/leer_search_console.sh   (necesita gh con acceso al repositorio)
set -euo pipefail
REPO=gviamedia/6estrellas
ID=$(gh api "repos/$REPO/actions/artifacts?name=search-console&per_page=1" --jq '.artifacts[0].id // empty')
if [ -z "$ID" ]; then echo "No hay artefacto de Search Console todavía (¿falta el secreto GSC_CREDENCIALES?)"; exit 1; fi
rm -rf /tmp/datos-sc && mkdir -p /tmp/datos-sc
gh api "repos/$REPO/actions/artifacts/$ID/zip" > /tmp/datos-sc/sc.zip
python3 -c "import zipfile; zipfile.ZipFile('/tmp/datos-sc/sc.zip').extractall('/tmp/datos-sc')"
rm /tmp/datos-sc/sc.zip
cat /tmp/datos-sc/resumen.json
echo "Datos en /tmp/datos-sc (consultas-7d.csv, consultas-28d.csv, paginas-28d.csv)"
