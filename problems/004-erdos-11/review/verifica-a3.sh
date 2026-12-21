#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
python3 -B -m unittest discover -s experiments -v
python3 -B experiments/contraste.py
python3 -B experiments/certifica25.py
python3 -B experiments/contraste25.py

cd lean
export LEAN_NUM_THREADS=1
lake build
(
    cd ../experiments
    python3 -B - <<'PY'
from certifica25 import A, R
from criba7 import por_residuos

print("import Erdos11\nopen Erdos11")
for nombre, lista in (("costeA", A), ("costeR", R)):
    fila = list(reversed(por_residuos(lista)))
    m = next(i for i, x in enumerate(fila) if x)
    print(f"example (F : Nat → Int) : {nombre} F = ponderada F {m} {fila[m:]} := by rfl")
PY
) | lake env lean --stdin

archivo=$(mktemp)
trap 'rm -f "$archivo"' EXIT
lake env leanexport Erdos11 -- \
    Erdos11.redondeo Erdos11.golpes Erdos11.terminoCociente Erdos11.domina \
    Erdos11.encierra Erdos11.signo Erdos11.comparacion25 > "$archivo"
bin="$(lean --print-prefix)/bin"
"$bin/leanchecker" --from-export "$archivo"
"$bin/con-ron" --verified --jobs=1 "$archivo"
