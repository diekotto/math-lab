#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
python3 experiments/solitarias.py
python3 experiments/dos-marcas.py control

cd lean
export LEAN_NUM_THREADS=1
lake build Erdos160.Comparaciones
archivo=$(mktemp)
trap 'rm -f "$archivo"' EXIT
lake env leanexport Erdos160.Comparaciones -- \
  Erdos160.Solitarias.{invariantes,distintas,controles,cuatro,maximo,completos} \
  Erdos160.Solitarias.{aparece,clasificacion,dosEn53,conserva,noDos,tresAdaptativas,equilibradas,noTresFijas} > "$archivo"
bin="$(lean --print-prefix)/bin"
"$bin/leanchecker" --from-export "$archivo"
"$bin/con-ron" --verified --jobs=1 "$archivo"
