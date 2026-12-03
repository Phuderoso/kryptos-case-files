#!/bin/bash
# PREREG251 Part A: K4 full scale: all 67,128 windows direct (alpha.bin^2); tier B (keys251b.bin, 11,940 windows) behind bank.bin and all.bin
# (themed144^2). 6 fresh nulls (209829-209834): direct at Y stride 10 (offset 0); bank / all.bin tier B at row stride 20 (offset 0). Declared in advance.
export OMP_NUM_THREADS=8; mkdir -p A; K4=$(cat k4.txt); s=$(date +%s); : > A/time.txt
[ ${#K4} -eq 97 ] || { echo "K4 length != 97"; exit 1; }
./gn217 $K4 x alpha.bin alpha.bin keys251.bin 1 0 100000 > A/k4_direct.txt; echo "direct $(( $(date +%s)-s ))s" >> A/time.txt
./gn217 $K4 bank.bin themed144.bin themed144.bin keys251b.bin 1 0 100000 > A/k4_bank.txt; echo "bank $(( $(date +%s)-s ))s" >> A/time.txt
./gn217 $K4 all.bin themed144.bin themed144.bin keys251b.bin 1 0 100000 > A/k4_all.txt; echo "all $(( $(date +%s)-s ))s" >> A/time.txt
while IFS=$'\t' read -r seed t sha; do
  [ ${#t} -eq 97 ] || { echo "null length != 97"; exit 1; }
  ./gn217 $t x alpha.bin alpha.bin keys251.bin 10 0 100000 > A/null${seed}_direct_y10.txt
  ./gn217 $t bank.bin themed144.bin themed144.bin keys251b.bin 20 0 100000 > A/null${seed}_bank_r20.txt
  ./gn217 $t all.bin themed144.bin themed144.bin keys251b.bin 20 0 100000 > A/null${seed}_all_r20.txt
  echo "null $seed $(( $(date +%s)-s ))s" >> A/time.txt
done < nulls251.tsv
