#!/usr/bin/env bash
# Repro registrada do ciclo 253 (caso 238, PREREG253): subconjunto REDUZIDO (~3 s), sem suporte externo.
# Reexecuta com fp253.py inalterado: G0 (offsets e recontagem), K4 T1 / T2 / F0, G1 (forca bruta), as primeiras 2.000 replicas
# de N1 (209845) e N2 (209846) (mesmo fluxo do gerador das rodadas registradas) e a planta 0 (209844).
# As 100.000 replicas, o portao P inteiro, a curva de potencia e o leave-one-out NAO sao reexecutados (~3,5 min; rodar fp253.py run).
set -euo pipefail
R="$(git rev-parse --show-toplevel)"
W="$(mktemp -d)"
python3 "$R/ci/check_c253.py" "$R" > "$W/ci253.txt"
python3 "$R/ci/cmp_float.py" "$W/ci253.txt" "$R/data/cycle253/ci253_ref.txt"
echo "c253 OK (REDUZIDO): offsets, K4 T1 6.202095, forca bruta igual, primeiras 2.000 replicas N1 / N2 e planta 0 conferem. 100.000 replicas / potencia / LOO nao reexecutados."
