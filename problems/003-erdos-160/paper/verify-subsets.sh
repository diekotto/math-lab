#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
node --single-threaded experiments/omisiones.mjs
node --single-threaded experiments/extremos.mjs
node --single-threaded experiments/subfamilias.mjs
python3 experiments/revisar-pesos.py

cd lean
export LEAN_NUM_THREADS=1
lake build
archivo=$(mktemp)
trap 'rm -f "$archivo"' EXIT
lake env leanexport Erdos160 -- \
  Erdos160.subconjuntoPropio Erdos160.sinUnPunto Erdos160.doceNecesarias \
  Erdos160.Pesos.subfamilias > "$archivo"
bin="$(lean --print-prefix)/bin"
"$bin/leanchecker" --from-export "$archivo"
"$bin/con-ron" --verified --jobs=1 "$archivo"
