#!/usr/bin/env bash
# Cycle 256 registered run (PREREG256). Own process group: setsid timeout 720 ./run256.sh OUTDIR
set -euo pipefail
T="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$1"; cd "$1"
echo "start $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)" > wall256.txt
{ time python3 "$T/au256.py" run ; } 2> time256.txt
echo "end $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)" >> wall256.txt
