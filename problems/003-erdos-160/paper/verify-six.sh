#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
python3 experiments/seis.py
python3 experiments/preguntas.py
python3 experiments/seis.py desigualdades
python3 experiments/seis.py auditar

cd lean
export LEAN_NUM_THREADS=1
lake build Erdos160.Preguntas
archivo=$(mktemp)
trap 'rm -f "$archivo"' EXIT
lake env leanexport Erdos160.Preguntas -- \
  Erdos160.Seis.{recuento,limite,validas,colorea53,sinUna,hasta58,unica58,conSeisEn53} \
  Erdos160.Seis.{maximoSeis,sieteNecesarios,cotas79,intervalo,maximoTramo,todoTramo,alcanza58} \
  Erdos160.Preguntas.{alMenos198,alMenos99,adaptativas,prefijadas,minimos} > "$archivo"
bin="$(lean --print-prefix)/bin"
"$bin/leanchecker" --from-export "$archivo"
"$bin/con-ron" --verified --jobs=1 "$archivo"
