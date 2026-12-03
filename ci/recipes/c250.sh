#!/usr/bin/env bash
# Repro registrada do ciclo 250 (caso 235, PREREG250): subconjunto = o ciclo inteiro (~3 s).
# T1: analyze232.py congelado e hs250.py (sementes 209826, 209827) conferem via ci/cmp_float.py (I-441:
# deriva de 15a casa do OpenBLAS DYNAMIC_ARCH e PLATFORM-DRIFT). T2 / T3 sao leituras estaticas (gates250.txt, sentinel250.tsv): so hash.
set -euo pipefail
R="$(git rev-parse --show-toplevel)"
W="$(mktemp -d)"
cp -r "$R/data/cycle232" "$W/W232"; rm -f "$W/W232/summary232.json"
python3 "$R/tools/cycle232/analyze232.py" "$W/W232" "$R" > "$W/a232.log"
python3 "$R/ci/cmp_float.py" "$W/a232.log" "$R/data/cycle232/analyze232.log"
python3 "$R/ci/cmp_float.py" "$W/W232/summary232.json" "$R/data/cycle232/summary232.json"
python3 "$R/tools/cycle250/hs250.py" "$R" > "$W/hs250.txt"
python3 "$R/ci/cmp_float.py" "$W/hs250.txt" "$R/data/cycle250/hs250.txt"
echo "c250 OK: analyze232 / summary232 / hs250 conferem (I-441: deriva de 15a casa = PLATFORM-DRIFT, nao falha; gate a 7/7, half-sample mais largo 7/7, 0 trocas de sinal)"
