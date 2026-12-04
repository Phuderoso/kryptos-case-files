#!/usr/bin/env bash
# Repro registrada do ciclo 254 (caso 239, PREREG254): subconjunto REDUZIDO (~15 s, gcc + python3, sem numpy).
# Compila sw254.c (inalterado), gera um banco SINTETICO de 86.731 alfabetos (o alpha.bin real fica fora do repo) + themed144.bin real (data/cycle254/support),
# e reexecuta: K4, recontagem independente em Python das celulas de maior contagem, plantas P0 / E0 e as primeiras 20 replicas de N1 / N2 nesse escopo.
# Os numeros registrados (T 7,330933, p_fw 0,224 / 0,228, 5.000 + 5.000 replicas, portoes) exigem o alpha.bin real: so hash (data/cycle254/SHA256SUMS).
set -euo pipefail
R="$(git rev-parse --show-toplevel)"
W="$(mktemp -d)"
python3 "$R/ci/check_c254.py" "$R" > "$W/ci254.txt"
python3 "$R/ci/cmp_float.py" "$W/ci254.txt" "$R/data/cycle254/ci254_ref.txt"
echo "c254 OK (REDUZIDO): banco sintetico + themed144 real, K4 / recontagem Python / plantas P0, E0 / 20 replicas N1 e N2 conferem. Numeros registrados nao reexecutados (alpha.bin fora do repo)."
