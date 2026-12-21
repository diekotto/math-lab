#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
bash review/verifica-a3.sh
python3 -B experiments/certifica26.py
python3 -B experiments/global_check.py

cd lean
export LEAN_NUM_THREADS=1
(
    cd ../experiments
    python3 -B - <<'PY'
from certifica26 import B, perfiles
from comparador import cocientes, momentos
from criba7 import por_residuos

h = por_residuos(B)
u = [int(q*10**9) for q in cocientes(26)]
print("import Erdos11\nopen Erdos11")
print(f"example : (List.range 27).map cota26 = {u} := by decide +kernel")
print(f"example : listaB = {list(B)} := by rfl")
print(f"example : histograma26 listaB = {list(h)} := datosB.2.2.2")
print(f"example (F : Nat → Int) : costeB F = ponderada F 17 {list(h[9::-1])} := by rfl")
filas = {(datos, fila) for _, datos, fila in perfiles()}
if len(filas) != 47:
    raise ValueError("Se esperaban 47 filas para comparar con Lean")
for datos, fila in sorted(filas):
    args = " ".join(map(str, datos))
    valores = list(momentos(fila)[:10])
    print(f"example : (List.range 10).map (momento26 {args}) = {valores} := by decide +kernel")
PY
) | lake env lean --stdin

archivo=$(mktemp)
trap 'rm -f "$archivo"' EXIT
lake env leanexport Erdos11 -- \
    Erdos11.incluye26 Erdos11.cocientes26 \
    Erdos11.cola26 Erdos11.datosB Erdos11.separaB Erdos11.descarte26 \
    Erdos11.exceso26 Erdos11.ocho26 Erdos11.filas26 Erdos11.seis26 \
    Erdos11.columna26 Erdos11.final26 > "$archivo"
bin="$(lean --print-prefix)/bin"
"$bin/leanchecker" --from-export "$archivo"
"$bin/con-ron" --verified --jobs=1 "$archivo"
