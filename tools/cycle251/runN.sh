#!/bin/bash
# PREREG251 deviation (declared in case 236): runAll.sh's 720 s timeout expired during the null loop (bank / all.bin took 267 s / ~270 s
# for tier B instead of the ~107 s extrapolated from the smoke). This re-runs ONLY the null loop of runA.sh, verbatim (same seeds, same
# strides: direct Y stride 10, bank / all.bin tier B row stride 20). Launched as: setsid timeout 420 ./runN.sh
export OMP_NUM_THREADS=8; mkdir -p A; s=$(date +%s); : > A/timeN.txt
while IFS=$'\t' read -r seed t sha; do
  [ ${#t} -eq 97 ] || { echo "null length != 97"; exit 1; }
  ./gn217 $t x alpha.bin alpha.bin keys251.bin 10 0 100000 > A/null${seed}_direct_y10.txt
  ./gn217 $t bank.bin themed144.bin themed144.bin keys251b.bin 20 0 100000 > A/null${seed}_bank_r20.txt
  ./gn217 $t all.bin themed144.bin themed144.bin keys251b.bin 20 0 100000 > A/null${seed}_all_r20.txt
  echo "null $seed $(( $(date +%s)-s ))s" >> A/timeN.txt
done < nulls251.tsv
