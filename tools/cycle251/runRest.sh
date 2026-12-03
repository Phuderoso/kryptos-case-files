#!/bin/bash
# PREREG251 declared deviation (case 236): runAll.sh's 720 s timeout killed the K4 all.bin run (no T line written) after
# P 9 s, direct 103 s, bank 267 s. This re-runs the rest of runA.sh verbatim: K4 all.bin tier B full scale, then runN.sh (null loop).
# Launched as: setsid timeout 1080 ./runRest.sh
export OMP_NUM_THREADS=8; K4=$(cat k4.txt); s=$(date +%s)
[ ${#K4} -eq 97 ] || { echo "K4 length != 97"; exit 1; }
./gn217 $K4 all.bin themed144.bin themed144.bin keys251b.bin 1 0 100000 > A/k4_all.txt; echo "all (rerun) $(( $(date +%s)-s ))s" >> A/time.txt
./runN.sh
