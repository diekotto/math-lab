#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
python3 experiments/ausencias.py
python3 experiments/fronteras.py
node --single-threaded experiments/ausencias.mjs
node --single-threaded experiments/omisiones.mjs
node --single-threaded experiments/fronteras.mjs

cd lean
export LEAN_NUM_THREADS=1
lake build Erdos160.Fronteras
archivo=$(mktemp)
trap 'rm -f "$archivo"' EXIT
lake env leanexport Erdos160.Fronteras -- \
  Erdos160.{sinUnPunto,subconjuntoPropio} \
  Erdos160.Hueco.{alcanza60,minimo} \
  Erdos160.Solitario.{aparece,dos} \
  Erdos160.Ausencias.{test,tope,minimoSiete,alcanza59,dosEn60,bloqueadas,dosEn59} \
  Erdos160.Fronteras.{cantidad,testigos,construir,cubrir,criterio,suficiente,clasificar} > "$archivo"
bin="$(lean --print-prefix)/bin"
"$bin/leanchecker" --from-export "$archivo"
"$bin/con-ron" --verified --jobs=1 "$archivo"
