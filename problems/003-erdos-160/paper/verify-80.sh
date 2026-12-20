#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
node --single-threaded experiments/ochenta.mjs

cd lean
export LEAN_NUM_THREADS=1
lake build Erdos160.Ochenta
archivo=$(mktemp)
trap 'rm -f "$archivo"' EXIT
lake env leanexport Erdos160.Ochenta -- \
  Erdos160.Ochenta.recuentos Erdos160.Ochenta.sinUno Erdos160.Ochenta.sinDos \
  Erdos160.Ochenta.sinTres > "$archivo"
bin="$(lean --print-prefix)/bin"
"$bin/leanchecker" --from-export "$archivo"
"$bin/con-ron" --verified --jobs=1 "$archivo"
