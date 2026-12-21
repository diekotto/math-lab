#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
python3 experiments/escalas.py

cd lean
export LEAN_NUM_THREADS=1
lake build Erdos160.Escalas
archivo=$(mktemp)
trap 'rm -f "$archivo"' EXIT
lake env leanexport Erdos160.Escalas -- \
  Erdos160.Escalas.{catalogo,locales,mismaPalabra,alcanzadas,cotas,exacta} > "$archivo"
bin="$(lean --print-prefix)/bin"
"$bin/leanchecker" --from-export "$archivo"
"$bin/con-ron" --verified --jobs=1 "$archivo"
