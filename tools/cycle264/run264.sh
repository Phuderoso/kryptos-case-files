#!/bin/bash
# PREREG264 run: plants, then K4, then 24 nulls, each through 4 scopes (as run243.sh). Resumable.
# Usage: setsid timeout 480 ./run264.sh  (dir with rk264, alpha.bin, azka.bin, themed144.bin, texts264.txt, qg27.bin, plants264.tsv, nulls264.tsv, k4.txt)
set -u
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-7}
run1 () { mkdir -p out/$1
  for sc in S1 S2 S3a S3b; do f=out/$1/$sc.txt
    if [ -s $f ] && tail -1 $f | grep -q '^T confs'; then continue; fi
    case $sc in
      S1) ./rk264 $2 alpha.bin alpha.bin eq texts264.txt qg27.bin 100000 50 > $f.tmp ;;
      S2) ./rk264 $2 themed144.bin themed144.bin all texts264.txt qg27.bin 100000 50 > $f.tmp ;;
      S3a) ./rk264 $2 alpha.bin azka.bin all texts264.txt qg27.bin 100000 50 > $f.tmp ;;
      S3b) ./rk264 $2 azka.bin alpha.bin all texts264.txt qg27.bin 100000 50 > $f.tmp ;;
    esac; mv $f.tmp $f; done
  echo "$(date +%T) done $1"; }
while IFS=$'\t' read -r id sc x y g f M n src o es ct; do run1 P$id $ct; done < plants264.tsv
[ "${PLANTS_ONLY:-0}" = 1 ] && exit 0
run1 K4 $(cat k4.txt)
while IFS=$'\t' read -r s ct; do run1 N$s $ct; done < nulls264.tsv
