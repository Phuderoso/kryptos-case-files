#!/usr/bin/env bash
# Cycle 258 registered run (PREREG258). Own process group: setsid timeout 480 ./run258.sh OUTDIR
set -euo pipefail
T="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$1"; cd "$1"
echo "start $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)" > wall258.txt
{ time OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 "$T/au258.py" run 4 ; } 2> time258.txt
echo "end $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)" >> wall258.txt
