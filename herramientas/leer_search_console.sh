#!/usr/bin/env bash
# Baja el último artefacto «search-console» (lo genera .github/workflows/search-console.yml) a /tmp/datos-sc.
# Uso: bash herramientas/leer_search_console.sh   (necesita gh con acceso al repositorio)
set -euo pipefail
REPO=gviamedia/6estrellas
ID=$(gh api "repos/$REPO/actions/artifacts?name=search-console&per_page=1" --jq '.artifacts[0].id // empty')
if [ -z "$ID" ]; then echo "No hay artefacto de Search Console todavía (¿falta el secreto GSC_CREDENCIALES?)"; exit 1; fi
rm -rf /tmp/datos-sc && mkdir -p /tmp/datos-sc
if ! gh api "repos/$REPO/actions/artifacts/$ID/zip" > /tmp/datos-sc/sc.zip 2>/dev/null; then
  # Desde la nube el host de descarga de artefactos suele estar bloqueado: se lee el resumen del registro del último run correcto.
  RUN=$(gh api "repos/$REPO/actions/workflows/search-console.yml/runs?status=success&per_page=1" --jq '.workflow_runs[0].id')
  JOB=$(gh api "repos/$REPO/actions/runs/$RUN/jobs" --jq '.jobs[0].id')
  echo "Artefacto no descargable; resumen del registro (run $RUN). Los CSV solo están en el artefacto."
  gh api "repos/$REPO/actions/jobs/$JOB/logs" | cut -c29- | sed -n '/"generado"/,/^\*\*\*$/p' | sed 's/\*\*\*/}/; s/^}$//' 
  exit 0
fi
python3 -c "import zipfile; zipfile.ZipFile('/tmp/datos-sc/sc.zip').extractall('/tmp/datos-sc')"
rm /tmp/datos-sc/sc.zip
cat /tmp/datos-sc/resumen.json
echo "Datos en /tmp/datos-sc (consultas-7d.csv, consultas-28d.csv, paginas-28d.csv)"
