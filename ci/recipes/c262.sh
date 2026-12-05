#!/usr/bin/env bash
# Repro registrada do ciclo 262 (caso 247, PREREG262): subconjunto REDUZIDO (~40-60 s, python3 + numpy + gcc com OpenMP).
# Reexecuta com au262.py / ex262.c / fp253.py / cn255.py inalterados: portoes G-DP e G-T1, portao R nos 2.000 primeiros
# replicados de cada estrato, A1 S1 exato (p 5-10), A2 S2 exato p 5, B1 exato e B2 nas 2.000 primeiras permutacoes.
# S3 p 6, A3 e os controles da parte B: so hash (rodar run262.sh).
set -euo pipefail
R="$(git rev-parse --show-toplevel)"
W="$(mktemp -d)"
OMP_NUM_THREADS=2 python3 "$R/ci/check_c262.py" "$R" > "$W/ci262.txt"
python3 "$R/ci/cmp_float.py" "$W/ci262.txt" "$R/data/cycle262/ci262_ref.txt"
echo "c262 OK (REDUZIDO): portoes, recontagem R (2.000/estrato), S1 exato, S2 p 5, B1 e B2 (2.000) conferem."
