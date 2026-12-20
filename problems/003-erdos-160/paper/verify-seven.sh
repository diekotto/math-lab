#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../lean"
export LEAN_NUM_THREADS=1
node --single-threaded ../experiments/siete.mjs
lake build Erdos160.Siete
bin="$(lean --print-prefix)/bin"
f=$(mktemp)
trap 'rm -f "$f"' EXIT
lake env leanexport Erdos160.Siete -- \
  Erdos160.Prescripcion.Siete.{impone,excluye} \
  Erdos160.Prescripcion.Siete.Caso{63,71}.{cantidad,fuerza,suficiente,exacto,cubre,propio} > "$f"
"$bin/leanchecker" --from-export "$f"
"$bin/con-ron" --verified --jobs=1 "$f"
