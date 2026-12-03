#!/usr/bin/env bash
# Repro registrada do ciclo 250 (caso 235, PREREG250): subconjunto = o ciclo inteiro (~3 s).
# T1: analyze232.py congelado deve sair byte-identico ao log publicado; hs250.py (sementes 209826, 209827) deve
# sair identico a data/cycle250/hs250.txt. T2 / T3 sao leituras estaticas (gates250.txt, sentinel250.tsv): so hash.
set -euo pipefail
R="$(git rev-parse --show-toplevel)"
W="$(mktemp -d)"
cp -r "$R/data/cycle232" "$W/W232"; rm -f "$W/W232/summary232.json"
python3 "$R/tools/cycle232/analyze232.py" "$W/W232" "$R" > "$W/a232.log"
cmp "$W/a232.log" "$R/data/cycle232/analyze232.log"
cmp "$W/W232/summary232.json" "$R/data/cycle232/summary232.json"
python3 "$R/tools/cycle250/hs250.py" "$R" > "$W/hs250.txt"
cmp "$W/hs250.txt" "$R/data/cycle250/hs250.txt"
echo "c250 OK: analyze232 byte-identico; hs250 identico (gate a 7/7, half-sample mais largo 7/7, 0 trocas de sinal)"
