#!/usr/bin/env bash
# Repro registrada do ciclo 258 (caso 243, PREREG258): subconjunto REDUZIDO (~30 s, python3 + numpy), sem suporte externo.
# Reexecuta com au258.py inalterado (e au256.py / cn255.py / fp253.py inalterados): as 24 plantas RT (209882), os limites
# NEG-D / NEG-F, G1 (K4 T1 = forca bruta no conjunto inteiro e nos 24 drops) e o bloco 0 do nulo registrado (209879, 6 x 2.500)
# no conjunto inteiro e no drop do assento 64. O bloco 1, os outros 23 drops, P+ e NEG NAO sao reexecutados (~100 s; rodar run258.sh).
set -euo pipefail
R="$(git rev-parse --show-toplevel)"
W="$(mktemp -d)"
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 "$R/ci/check_c258.py" "$R" > "$W/ci258.txt"
python3 "$R/ci/cmp_float.py" "$W/ci258.txt" "$R/data/cycle258/ci258_ref.txt"
echo "c258 OK (REDUZIDO): RT, limites NEG, G1 e bloco 0 (cheio + drop 64) conferem. Bloco 1, outros drops, P+ e NEG nao reexecutados."
