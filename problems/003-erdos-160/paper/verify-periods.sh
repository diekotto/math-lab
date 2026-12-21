#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
python3 experiments/ciclos.py
python3 experiments/contrastar-ciclos.py
python3 experiments/dobles.py
python3 experiments/probar-desigualdades.py
python3 experiments/nueve.py

cd lean
export LEAN_NUM_THREADS=1
lake build Erdos160.Dobles
archivo=$(mktemp)
trap 'rm -f "$archivo"' EXIT
lake env leanexport Erdos160.Dobles -- \
  Erdos160.Ciclos.{dosCopias,tresCopias,desdeDoble,imposiblePar,pequenos,existe23,ejemplo72} \
  Erdos160.Ciclos.{maximoCircular,clasificacionCircular,maximoDoble} \
  Erdos160.Dobles.{cinco,invariantes,distintas,controles,ejemplos,alcanza,porPeriodo,maximo,umbral} > "$archivo"
bin="$(lean --print-prefix)/bin"
"$bin/leanchecker" --from-export "$archivo"
"$bin/con-ron" --verified --jobs=1 "$archivo"
