#!/usr/bin/env bash
# Cycle 254 registered run (PREREG254). Own process group: setsid timeout 600 ./run254.sh OUTDIR [TOOL]
# TOOL defaults to the compiled sw254; for the I-454 dry run pass `true` (nothing is computed). Bash built-ins only for timing (no /usr/bin/time).
set -euo pipefail
T="$(cd "$(dirname "$0")" && pwd)"; W="${W:-/workspace/k4c254-w}"
TOOL="${2:-$W/sw254}"; NP=6
K4=${K4X:-OBKRUOXOGHULBSOLIFBBWFLRVQQPRNGKSSOTWTQSJQSSEKZZWATJKLUDIAWINFBNYPVTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR}
N1=${N1:-5000}; N2=${N2:-5000}; NC=${NC:-200}
mkdir -p "$1"; cd "$1"
echo "start $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)" > wall254.txt
TIMEFORMAT='real %R user %U sys %S'
{ time {
  "$TOOL" eval $W/alpha.bin $W/themed144.bin $K4 > k4_eval.txt
  python3 "$T/plants254.py" $W/alpha.bin $W/themed144.bin plants254.tsv
  while IFS=$'\t' read -r nm idn m k wp ne ct; do "$TOOL" eval $W/alpha.bin $W/themed144.bin $ct > "plant_$nm.txt"; done < plants254.tsv
  run_null() { # kind seed n tag
    local per=$(( ($3 + NP - 1) / NP )) pids=()
    for ((j=0;j<NP;j++)); do a=$((j*per)); b=$(( a+per > $3 ? $3 : a+per )); [ $a -lt $b ] || continue
      "$TOOL" null $W/alpha.bin $W/themed144.bin $K4 $1 $2 $a $b > "$4.part$j" & pids+=($!); done
    wait "${pids[@]}"; cat "$4".part* | sort -n > "$4.txt"; rm -f "$4".part*
  }
  run_null N1 209851 $N1 null_N1
  run_null N2 209852 $N2 null_N2
  run_null N1 209854 $NC null_cal
} ; } 2> time254.txt
echo "end $(date -Is) load $(cut -d' ' -f1-3 /proc/loadavg)" >> wall254.txt
