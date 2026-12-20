#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
python3 experiments/complementos.py
(
  cd lean
  export LEAN_NUM_THREADS=1
  lake build Erdos160.Dieciocho
  bin="$(lean --print-prefix)/bin"
  f=$(mktemp)
  trap 'rm -f "$f"' EXIT
  lake env leanexport Erdos160.Dieciocho -- \
    Erdos160.Prescripcion.Siete.{impone,excluye} \
    Erdos160.Prescripcion.Siete.Caso69.{cantidad,fuerza,margenes,suficiente,exacto,cubre,propio} > "$f"
  "$bin/leanchecker" --from-export "$f"
  "$bin/con-ron" --verified --jobs=1 "$f"
)
python3 experiments/complementos.py complementos
python3 experiments/complementos.py componentes
python3 experiments/ampliar-marcas.py
