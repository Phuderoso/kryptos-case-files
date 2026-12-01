#!/bin/bash
# Cycle 247 driver (PREREG247).  setsid timeout 480 ./run247.sh   (dir with ser246.py, null247.py, partb247.py, tri245.py,
# sa246 built from sa246.c (sha 4cef65a6...), kryptos_text.py, texts243.txt, qg.bin, cfgA246.json, bank.bin, all.bin, alpha.bin)
set -e
python3 null247.py expect > expect247.txt
python3 null247.py relaxed 209816 relaxed247.json > relaxed247.txt
python3 null247.py sweep ../repo > sweep247.txt
python3 memb247.py > memb247.txt
python3 twin247.py > twin247.txt
python3 val218.py ../repo/tools/cycle218/keys218.bin ../repo/tools/cycle218/keys218.tsv > val218.txt
python3 partb247.py plants plantsC247.tsv
python3 partb247.py nulls nullsC247.tsv
python3 partb247.py jobs plantsC247.tsv nullsC247.tsv jobsC247.txt
split -n l/8 -d jobsC247.txt jc_
for f in jc_0*; do ./sa246 < $f > $f.out & done; wait
cat jc_0*.out > saC247.txt; rm -f jc_0*
python3 partb247.py score plantsC247.tsv saC247.txt > gateC247.txt
echo RUN247 DONE
