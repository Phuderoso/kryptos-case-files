#!/usr/bin/env bash
# Repro registrada do ciclo 259 (caso 244, PREREG259): subconjunto REDUZIDO (~30 s, python3 + numpy), sem suporte externo.
# Reexecuta com au259.py inalterado (e ld257.py / cn255.py / fp253.py inalterados): portao RC (recontagem do N1 do caso 242,
# 209873), RT (6 textos cifrados), z das 10 celulas do K4 contra os 400 primeiros embaralhamentos da referencia (209885), a parte B
# (I-481, 209890) e a leitura K104 do caso 242 A. Calibracao A1, poder, A2 e A3 NAO sao reexecutados (~2 min; rodar run259.sh).
set -euo pipefail
R="$(git rev-parse --show-toplevel)"
W="$(mktemp -d)"
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 "$R/ci/check_c259.py" "$R" > "$W/ci259.txt"
python3 "$R/ci/cmp_float.py" "$W/ci259.txt" "$R/data/cycle259/ci259_ref.txt"
echo "c259 OK (REDUZIDO): RC, RT, z A1 (400 refs), parte B e K104 conferem. Calibracao, poder, A2 e A3 nao reexecutados."
