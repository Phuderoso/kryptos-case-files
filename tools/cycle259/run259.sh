#!/usr/bin/env bash
# Cycle 259 registered run (PREREG259). Own process group: setsid timeout 480 ./run259.sh OUTDIR
set -euo pipefail
T="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$1"; cd "$1"
echo "start $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)" > wall259.txt
{ time OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 python3 "$T/au259.py" run ; } 2> time259.txt
echo "end $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)" >> wall259.txt
