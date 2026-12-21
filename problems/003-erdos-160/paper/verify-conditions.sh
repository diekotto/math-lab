#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
node --single-threaded experiments/causas.mjs
python3 experiments/revisar-causas.py

cd lean
export LEAN_NUM_THREADS=1
lake build Erdos160.Universo
archivo=$(mktemp)
trap 'rm -f "$archivo"' EXIT
lake env leanexport Erdos160.Universo -- \
  Erdos160.Causas.equivalencia Erdos160.Causas.recuento Erdos160.Causas.sinRepetir \
  Erdos160.Causas.exacto Erdos160.Causas.seleccion Erdos160.Causas.obstruccion \
  Erdos160.Causas.distintas Erdos160.Causas.verificadas Erdos160.Causas.separadas \
  Erdos160.Causas.alternativas Erdos160.Causas.testigo19 Erdos160.Causas.dosFilas19 > "$archivo"
bin="$(lean --print-prefix)/bin"
"$bin/leanchecker" --from-export "$archivo"
"$bin/con-ron" --verified --jobs=2 "$archivo"
