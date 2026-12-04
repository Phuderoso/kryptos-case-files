#!/usr/bin/env bash
# Repro registrada do ciclo 255 (caso 240, PREREG255): subconjunto REDUZIDO (~10 s, python3 + numpy), sem suporte externo.
# Reexecuta com cn255.py inalterado: plantas RT 0-5 (209856), K4 T1 / forca bruta / carga, e as primeiras 2.000 replicas de cada
# estrato S1-S9 e do portao M (fluxos de 209857, mesmo lote 1 das rodadas registradas); confere o sha do alpha.bin publicado.
# As 20.000 replicas por estrato, a calibracao (209858) e o N1 novo (209859) NAO sao reexecutados (~1,5 min; rodar run255.sh).
set -euo pipefail
R="$(git rev-parse --show-toplevel)"
W="$(mktemp -d)"
python3 "$R/ci/check_c255.py" "$R" > "$W/ci255.txt"
python3 "$R/ci/cmp_float.py" "$W/ci255.txt" "$R/data/cycle255/ci255_ref.txt"
echo "c255 OK (REDUZIDO): plantas RT 0-5, K4 T1 6.202095, primeiras 2.000 replicas de S1-S9 e M, alpha.bin sha conferem. 20.000 replicas / calibracao nao reexecutadas."
