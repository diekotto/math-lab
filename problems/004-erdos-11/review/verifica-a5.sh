#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
bash review/verifica-a4.sh
python3 -B experiments/separacion.py
python3 -B experiments/contraste37.py
python3 -B experiments/contraste43.py

cd lean
export LEAN_NUM_THREADS=1
(
    cd ../experiments
    python3 -B - <<'PY'
import sys

from comparador import cocientes
from contraste37 import LISTAS
from contraste43 import LISTAS as MAYORES
from criba7 import por_residuos
from decision import etapa, modelos
from test_cruces import cotas
from test_decision import CORTA25, CORTA26

print("import Erdos11\nopen Erdos11")
print("set_option maxHeartbeats 4000000")
print(f"example : (List.range 44).map cota26 = {[int(q*10**9) for q in cocientes(43)]} := by decide +kernel")
for k, a in (LISTAS | MAYORES).items():
    print(f"example : histograma7 {k} {list(a)} = {list(por_residuos(a))} := by decide +kernel")
print(f"example : (List.range 7).map (cotaConResto 125000) = {cotas()} := by decide +kernel")
for a in (CORTA25, CORTA26):
    k = len(a)
    h = list(por_residuos(a))
    print(f"example : corta{k} = {list(a)} := by rfl")
    print(f"example : histograma7 {k} corta{k} = {h} := by decide +kernel")
for k in range(1, 21):
    if etapa(k, 3, k, 10) != tuple(range(1, k+1)):
        raise ValueError(f"No se ha certificado el tamaño {k}")
print(f"Casos 1 a 20 comprobados. En 20 hay {len(set(modelos(20, 3)))} histogramas.", file=sys.stderr)
print("example : falta 110 20 = 11 := by decide +kernel")
print("example : 110 ∣ 464-24 := by decide +kernel")
print("""example :
    (List.range 3).map (sumaCorte (fun i => if i = 0 then 9 else 25)
      [(2,29),(3,-64),(4,36)]) = [1,-1,1] := by decide +kernel""")
PY
) | lake env lean --stdin

archivo=$(mktemp)
trap 'rm -f "$archivo"' EXIT
lake env leanexport Erdos11 -- \
    Erdos11.colision Erdos11.colisionPrima Erdos11.amplia Erdos11.obligatorio \
    Erdos11.realizaPareja Erdos11.parejaForzada Erdos11.paresResiduo Erdos11.pasoCorte Erdos11.cambiosCorte \
    Erdos11.reduccionFijas Erdos11.ventajaHueco Erdos11.extraeForma \
    Erdos11.estabilizaCorte Erdos11.fermatDos Erdos11.ordenes Erdos11.cola109 \
    Erdos11.datosCorta25 Erdos11.datosCorta26 Erdos11.rectangulo25 \
    Erdos11.pasoCadena26 Erdos11.amplitud26 \
    Erdos11.datosEquilibrio Erdos11.cotasEquilibrio Erdos11.salidasMaximas Erdos11.fila84 \
    Erdos11.cocientesCruces Erdos11.dominaCiclo \
    Erdos11.lucas Erdos11.libreLucas Erdos11.cocientes43 \
    Erdos11.transformaPuntos Erdos11.dominaPuntos > "$archivo"
bin="$(lean --print-prefix)/bin"
"$bin/leanchecker" --from-export "$archivo"
"$bin/con-ron" --verified --jobs=1 "$archivo"
