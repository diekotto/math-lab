#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
node --single-threaded experiments/reflexion.mjs --auditar
node --single-threaded experiments/extremos.mjs
cd lean
export LEAN_NUM_THREADS=1
lake build
archivo=$(mktemp)
trap 'rm -f "$archivo"' EXIT
lake env leanexport Erdos160 -- \
  Erdos160.simetrica71 Erdos160.minimoReflexion79 Erdos160.equivalencia \
  Erdos160.cuatroNecesarias Erdos160.casiExacta Erdos160.otraExacta \
  Erdos160.casiNoVale Erdos160.sieteEn78 Erdos160.ochoEn79 > "$archivo"
bin="$(lean --print-prefix)/bin"
"$bin/leanchecker" --from-export "$archivo"
"$bin/con-ron" --verified --jobs=1 "$archivo"
