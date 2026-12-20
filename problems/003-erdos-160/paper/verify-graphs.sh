#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
python3 experiments/realizar.py
python3 experiments/direcciones.py
cd lean
export LEAN_NUM_THREADS=1
lake build Erdos160.Union Erdos160.Direcciones
bin="$(lean --print-prefix)/bin"
f=$(mktemp)
trap 'rm -f "$f"' EXIT
lake env leanexport Erdos160.Union Erdos160.Direcciones -- \
  Erdos160.Ramsey.{simultanea,esquina} \
  Erdos160.Palabras.{terna,genera,privadas} \
  Erdos160.Subconjuntos.{contar,positiva,iguales,pieza} \
  Erdos160.Grafo.{inyectiva,intervalo,soloAristas,deArista,tres,tresNecesarios,equivale,salto} \
  Erdos160.Geometria.{proyectar,mismaArista,propia,equivale,adicional,inferior,reduccion,representar,dominio,intervalos} \
  Erdos160.Direcciones.{sinLlevadas,esfera,mismaDireccion,codigoInyectivo,mismaCopia,contactoIzq,contactoDer,contactos} > "$f"
"$bin/leanchecker" --from-export "$f"
"$bin/con-ron" --verified --jobs=1 "$f"
