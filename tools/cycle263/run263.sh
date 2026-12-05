#!/usr/bin/env bash
# Cycle 263 registered run (PREREG263). Own process group: setsid timeout 600 ./run263.sh OUTDIR
set -euo pipefail
T="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$1"; cd "$1"
echo "start $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)" > wall263.txt
{ time OMP_NUM_THREADS=7 python3 "$T/pn263.py" run ; } 2> time263.txt
echo "end $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)" >> wall263.txt
