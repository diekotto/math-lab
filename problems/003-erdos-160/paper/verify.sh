#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
node --single-threaded experiments/reflexion.mjs --auditar
node --single-threaded experiments/extremos.mjs
cd lean
export LEAN_NUM_THREADS=1
lake build Erdos160.Par
archivo=$(mktemp)
trap 'rm -f "$archivo"' EXIT
lake env leanexport Erdos160.Par -- \
  Erdos160.simetrica71 Erdos160.minimoReflexion79 Erdos160.ejemplos74 \
  Erdos160.simetrica74 Erdos160.minimoReflexion78 Erdos160.maximoReflexion > "$archivo"
bin="$(lean --print-prefix)/bin"
"$bin/leanchecker" --from-export "$archivo"
"$bin/con-ron" --verified --jobs=1 "$archivo"
