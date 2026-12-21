#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
node --single-threaded experiments/omisiones.mjs
node --single-threaded experiments/extremos.mjs
node --single-threaded experiments/ternas.mjs
python3 experiments/revisar-ternas.py

cd lean
export LEAN_NUM_THREADS=1
lake build Erdos160.Obstruccion
archivo=$(mktemp)
trap 'rm -f "$archivo"' EXIT
lake env leanexport Erdos160.Obstruccion -- \
  Erdos160.subconjuntoPropio Erdos160.sinUnPunto Erdos160.treintaYSeisNecesarias Erdos160.monocroma19 \
  Erdos160.Grupos.subfamilias Erdos160.obstruccion > "$archivo"
bin="$(lean --print-prefix)/bin"
"$bin/leanchecker" --from-export "$archivo"
"$bin/con-ron" --verified --jobs=1 "$archivo"
