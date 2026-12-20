#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../lean"
export LEAN_NUM_THREADS=1
lake build Erdos160.Veinte
bin="$(lean --print-prefix)/bin"
dir=$(mktemp -d)
trap 'rm -f "$dir/entrada.cnf" "$dir/prueba-75.lrat" "$dir/prueba-78.lrat" "$dir/teoremas"; rmdir "$dir"' EXIT

for n in 75 78; do
  lake env lean --run ../experiments/Certificar.lean "$n" > "$dir/entrada.cnf"
  node --single-threaded ../experiments/veinte.mjs "$n" "$dir/entrada.cnf"
  estado=0
  "$bin/cadical" -q --lrat "$dir/entrada.cnf" "$dir/prueba-$n.lrat" || estado=$?
  if [[ "$estado" != 20 ]]; then
    printf 'CaDiCaL terminó con código %s. Se esperaba 20.\n' "$estado" >&2
    exit 1
  fi
  lake env lean --run ../experiments/Certificar.lean "$n" "$dir/prueba-$n.lrat"
done

lake env leanexport Erdos160.Veinte -- \
  Erdos160.Prescripcion.{normalizar,tres,modelo,exclusion,exclusionParcial,aplicar,subpatron,minimo} \
  Erdos160.Prescripcion.Veinte.{cantidad,suficiente,anterior,cubre,propio,imposible,nueveNecesarios,frontera} \
  Erdos160.Prescripcion.Veinte.{sieteImposibles,ochoConUnaMenos,ochoIniciales} \
  > "$dir/teoremas"
"$bin/leanchecker" --from-export "$dir/teoremas"
"$bin/con-ron" --verified --jobs=1 "$dir/teoremas"
