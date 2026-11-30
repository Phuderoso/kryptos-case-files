#!/bin/bash
# Cycle 246 driver (PREREG246).  Usage: setsid timeout 480 ./run246.sh  (dir with ser246.py, partb246.py, tri245.py,
# sa246 (built from sa246.c), kryptos_text.py, texts243.txt, qg.bin)
set -e
python3 ser246.py gen 209809 209810 cfgA246.json
python3 ser246.py run resA246.json cfgA246.json > runA246.log
python3 partb246.py plants plantsB246.tsv
python3 partb246.py jobs plantsB246.tsv plants jobsB_plants.txt
split -n l/8 -d jobsB_plants.txt jb_
for f in jb_0*; do ./sa246 < $f > $f.out & done; wait
cat jb_0*.out > saB_plants.txt; rm -f jb_0*
python3 partb246.py score plantsB246.tsv saB_plants.txt > gateB246.txt
CELLS=$(awk '$NF=="RECOVERED"{print $2":"$3}' gateB246.txt | paste -sd, -)
if [ -n "$CELLS" ]; then
  python3 partb246.py jobs plantsB246.tsv k4nulls jobsB_k4.txt "$CELLS"
  split -n l/8 -d jobsB_k4.txt jk_
  for f in jk_0*; do ./sa246 < $f > $f.out & done; wait
  cat jk_0*.out > saB_k4nulls.txt; rm -f jk_0*
else echo "no testable cell: K4 not run in Part B" > saB_k4nulls.txt; fi
echo RUN246 DONE
