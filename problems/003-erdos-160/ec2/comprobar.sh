#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p runs
c++ -O3 -std=c++20 -I ../experiments ramas.cpp -o runs/ramas
python3 prueba.py "$@"
terraform fmt -check
terraform validate
terraform test
