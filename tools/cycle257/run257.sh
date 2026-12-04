#!/usr/bin/env bash
# Cycle 257 registered run (PREREG257). Own process group: setsid timeout 600 ./run257.sh OUTDIR
set -euo pipefail
T="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$1"; cd "$1"
echo "start $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)" > wall257.txt
{ time python3 "$T/ld257.py" run ; } 2> time257.txt
echo "end $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)" >> wall257.txt
