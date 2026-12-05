#!/usr/bin/env bash
# Cycle 260 registered run (PREREG260). Own process group: setsid timeout 600 ./run260.sh OUTDIR
set -euo pipefail
T="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$1"; cd "$1"
echo "start $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)" > wall260.txt
{ time OMP_NUM_THREADS=6 python3 "$T/pn260.py" run ; } 2> time260.txt
echo "end $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)" >> wall260.txt
