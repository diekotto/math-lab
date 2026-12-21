#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

c++ -O3 -std=c++20 -Wall -Wextra -Werror experiments/contrastar-prescripciones.cpp -o "$tmp/revisar"
tablas=()
for k in 4 5 6 7 8; do
    f="paper/output/prescriptions$k.txt.gz"
    if [[ "$k" == 8 ]]; then f=paper/output/prescriptions.txt.gz; fi
    if [[ ! -f "$f" ]]; then
        f="$tmp/$k.txt.gz"
        python3 experiments/prescripciones.py --generar "$k" > "$f"
    fi
    tablas+=("$f")
    python3 experiments/prescripciones.py "$f" "$k"
    gzip -dc "$f" | "$tmp/revisar" "$k"
done
python3 experiments/umbrales.py
echo Literales > "$tmp/modulos"
python3 experiments/certificar.py "$tmp" "${tablas[@]}" >> "$tmp/modulos"

cd lean
export LEAN_NUM_THREADS=1
lake build Erdos160.Clasificar
cp Literales.lean "$tmp/"
export LEAN_PATH="$tmp:${LEAN_PATH:-}"
while IFS= read -r m; do
    echo "$m"
    lake env lean -M 1940 -R "$tmp" -j1 -o "$tmp/$m.olean" "$tmp/$m.lean"
done < "$tmp/modulos"

lake env leanexport Total -- Erdos160.Cierre.{intervalos,prolongar,maximo} \
    Erdos160.Prescripciones.{inferior,alcanza} > "$tmp/prueba"
bin="$(lean --print-prefix)/bin"
"$bin/leanchecker" --from-export "$tmp/prueba"
"$bin/con-ron" --verified --jobs=1 "$tmp/prueba"
