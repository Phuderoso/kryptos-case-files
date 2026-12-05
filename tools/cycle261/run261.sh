#!/usr/bin/env bash
# Cycle 261 registered run (PREREG261). Own process group: setsid timeout 600 ./run261.sh OUTDIR
set -euo pipefail
T="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$1"; cd "$1"
echo "start $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)" > wall261.txt
{ time OMP_NUM_THREADS=7 python3 "$T/pc261.py" run ; } 2> time261.txt
echo "end $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)" >> wall261.txt
