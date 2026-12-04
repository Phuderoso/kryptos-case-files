#!/usr/bin/env bash
# Repro registrada do ciclo 257 (caso 242, PREREG257): subconjunto REDUZIDO (~4 s, python3 + numpy), sem suporte externo
# (o banco perms97.bin nao esta no repo). Reexecuta com ld257.py inalterado (e cn255.py / fp253.py inalterados): portao GB
# (209878), cargas diretas do K4 (AZ / KA, w 0-3), a celula B AZ q 0.2 inteira (N0 209872, N1 209873, 200 plantas 209874),
# C1 inteiro (209877) e C2 periodo 1 / S1 (209876). Parte A atras do banco, as outras 9 celulas B e o resto de C2 NAO sao
# reexecutados (~2 min com o banco; rodar run257.sh).
set -euo pipefail
R="$(git rev-parse --show-toplevel)"
W="$(mktemp -d)"
python3 "$R/ci/check_c257.py" "$R" > "$W/ci257.txt"
python3 "$R/ci/cmp_float.py" "$W/ci257.txt" "$R/data/cycle257/ci257_ref.txt"
echo "c257 OK (REDUZIDO): GB, cargas diretas, celula B AZ q 0.2, C1 e C2 periodo 1 conferem. Parte A (banco) e as outras celulas nao reexecutadas."
