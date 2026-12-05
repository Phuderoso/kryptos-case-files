#!/usr/bin/env bash
# Cycle 262 registered run (PREREG262). Own process group: setsid timeout 600 ./run262.sh OUTDIR
set -euo pipefail
T="$(cd "$(dirname "$0")" && pwd)"
gcc -O2 -fopenmp -o "$T/ex262" "$T/ex262.c" -lm
mkdir -p "$1"; cd "$1"
echo "start $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)" > wall262.txt
{ time OMP_NUM_THREADS=3 python3 "$T/au262.py" run ; } 2> time262.txt
echo "end $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)" >> wall262.txt
