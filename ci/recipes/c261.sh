#!/usr/bin/env bash
# Repro registrada do ciclo 261 (caso 246, PREREG261): subconjunto REDUZIDO (~20-40 s, python3 + numpy + gcc com OpenMP).
# Reexecuta com pc261.py / pc261.c / ld257.py inalterados: portoes G1-G3, S4 e S3 do K4 nas 10 celulas e a celula AZ q 0.2
# inteira (N0 5.000, M 1.000, teto de poder, p do K4). As outras celulas, N1, E, PC e o Viterbi: so hash (rodar run261.sh).
set -euo pipefail
R="$(git rev-parse --show-toplevel)"
W="$(mktemp -d)"
python3 "$R/ci/check_c261.py" "$R" > "$W/ci261.txt"
python3 "$R/ci/cmp_float.py" "$W/ci261.txt" "$R/data/cycle261/ci261_ref.txt"
echo "c261 OK (REDUZIDO): portoes, S4/S3 do K4 nas 10 celulas e a celula AZ q 0.2 conferem."
