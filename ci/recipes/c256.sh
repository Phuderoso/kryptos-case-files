#!/usr/bin/env bash
# Repro registrada do ciclo 256 (caso 241, PREREG256): subconjunto REDUZIDO (~10 s, python3 + numpy), sem suporte externo.
# Reexecuta com au256.py inalterado (e cn255.py / fp253.py inalterados): as 24 plantas RT (209861), K4 T1 / forca bruta,
# as primeiras 2.000 replicas de cada estrato R3 (fluxos de 209862, lote 1 da rodada registrada) e o drop R2 do assento 64 inteiro (209866).
# R3 completo (20.000 x 6), R1 (janelas de periodo), calibracoes, os outros 23 drops e P+ / NEG NAO sao reexecutados (~4 min; rodar run256.sh).
set -euo pipefail
R="$(git rev-parse --show-toplevel)"
W="$(mktemp -d)"
python3 "$R/ci/check_c256.py" "$R" > "$W/ci256.txt"
python3 "$R/ci/cmp_float.py" "$W/ci256.txt" "$R/data/cycle256/ci256_ref.txt"
echo "c256 OK (REDUZIDO): plantas RT 24/24, K4 T1 6.202095, primeiras 2.000 replicas de R3 S1-S6, drop R2 do assento 64 conferem. R1, calibracoes e os outros drops nao reexecutados."
