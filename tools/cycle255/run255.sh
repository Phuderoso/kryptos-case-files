#!/usr/bin/env bash
# Cycle 255 registered run (PREREG255). Own process group: setsid timeout 600 ./run255.sh OUTDIR [TOOL]
# TOOL defaults to python3 cn255.py; the I-454 dry run passes `true`.
set -euo pipefail
T="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$1"; cd "$1"
echo "start $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)" > wall255.txt
if [ "${2:-}" = "true" ]; then { time true ; } 2> time255.txt; else { time python3 "$T/cn255.py" run ; } 2> time255.txt; fi
echo "end $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)" >> wall255.txt
