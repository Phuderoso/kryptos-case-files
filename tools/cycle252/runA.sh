#!/bin/bash
# PREREG252 Part A: K4 full scale, rest252.bin (55,188 windows) behind bank.bin and all.bin (themed144^2), gn252; then 6 fresh nulls
# (209838-209843) at row stride 20 (offset 0) in both scopes. Per-step timeouts (I-445): K4 300 s per scope, null 60 s per scope.
export OMP_NUM_THREADS=8; mkdir -p A; K4=$(cat k4.txt); s=$(date +%s); : > A/time.txt
[ ${#K4} -eq 97 ] || { echo "K4 length != 97"; exit 1; }
for sc in bank all; do
  timeout 300 ./gn252 $K4 $sc.bin themed144.bin themed144.bin rest252.bin 1 0 100000 > A/k4_$sc.txt; echo "k4 $sc rc $? $(( $(date +%s)-s ))s load $(cut -d' ' -f1 /proc/loadavg)" >> A/time.txt
done
while IFS=$'\t' read -r seed t sha; do
  [ ${#t} -eq 97 ] || { echo "null length != 97"; exit 1; }
  for sc in bank all; do
    timeout 60 ./gn252 $t $sc.bin themed144.bin themed144.bin rest252.bin 20 0 100000 > A/null${seed}_${sc}_r20.txt; echo "null $seed $sc rc $? $(( $(date +%s)-s ))s load $(cut -d' ' -f1 /proc/loadavg)" >> A/time.txt
  done
done < nulls252.tsv
