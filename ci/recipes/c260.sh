#!/usr/bin/env bash
# Repro registrada do ciclo 260 (caso 245, PREREG260): subconjunto REDUZIDO (~20-40 s, python3 + numpy + gcc com OpenMP), sem
# suporte externo (o banco perms97.bin nao esta no repo). Reexecuta com pn260.py / pn260.c inalterados: cargas diretas do K4 nas
# 832 celulas, recontagem independente (forca bruta) dessas 832 e a parte D inteira (10.000 embaralhamentos, 209895). Parte A
# atras do banco, as plantas e a parte E NAO sao reexecutadas (~6 min com o banco; rodar run260.sh).
set -euo pipefail
R="$(git rev-parse --show-toplevel)"
W="$(mktemp -d)"
python3 "$R/ci/check_c260.py" "$R" > "$W/ci260.txt"
python3 "$R/ci/cmp_float.py" "$W/ci260.txt" "$R/data/cycle260/ci260_ref.txt"
echo "c260 OK (REDUZIDO): cargas diretas, recontagem 832/832 e parte D conferem. Parte A (banco), plantas e E nao reexecutadas."
