#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
python3 experiments/ausencias.py
node --single-threaded experiments/ausencias.mjs
node --single-threaded experiments/omisiones.mjs

cd lean
export LEAN_NUM_THREADS=1
lake build Erdos160.Ausencias
archivo=$(mktemp)
trap 'rm -f "$archivo"' EXIT
lake env leanexport Erdos160.Ausencias -- \
  Erdos160.{sinUnPunto,subconjuntoPropio} \
  Erdos160.Hueco.{alcanza60,minimo} \
  Erdos160.Solitario.{aparece,dos} \
  Erdos160.Ausencias.{test,tope,minimoSiete,alcanza59,dosEn60,bloqueadas,dosEn59} > "$archivo"
bin="$(lean --print-prefix)/bin"
"$bin/leanchecker" --from-export "$archivo"
"$bin/con-ron" --verified --jobs=1 "$archivo"
