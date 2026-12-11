#!/usr/bin/env bash
# Cycle 272 registered run (PREREG272). Own process group: setsid timeout 600 ./run272.sh OUTDIR
set -euo pipefail
T="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$1"; cd "$1"
echo "start $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)" > wall272.txt
{ time OMP_NUM_THREADS=7 python3 "$T/afb272.py" run --k4 ; } 2> time272.txt
echo "end $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)" >> wall272.txt
