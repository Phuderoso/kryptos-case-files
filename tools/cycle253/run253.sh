#!/usr/bin/env bash
# Cycle 253 registered run (PREREG253). Own process group: setsid timeout 600 ./run253.sh OUTDIR
set -euo pipefail
T="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$1"; cd "$1"
echo "start $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)" > wall253.txt
/usr/bin/time -v python3 "$T/fp253.py" run 2> time253.txt
echo "end $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)" >> wall253.txt
