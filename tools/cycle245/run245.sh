#!/bin/bash
# Cycle 245 driver. Usage: setsid timeout 480 ./run245.sh   (dir with tri245.py, kc245, kryptos_text.py, lists, texts243.txt)
set -e
python3 tri245.py sat sat245.json
mkdir -p outK
K4=$(python3 -c "from kryptos_text import K4;print(K4)")
declare -A SC=([K1]="themed144.bin themed144.bin" [K2a]="alpha.bin themed144.bin" [K2b]="themed144.bin alpha.bin" [K3a]="alpha.bin azka.bin" [K3b]="azka.bin alpha.bin")
for s in K1 K2a K2b K3a K3b; do ./kc245 ${SC[$s]} $K4 all > outK/K4_$s.txt; done
python3 - <<'PY' > kjobs.txt
import json
sat = json.load(open('sat245.json')); pl = {r['label']: r for r in json.load(open('plants245.json'))}
T = [tuple(l.split()) for l in open('nulls245.tsv')] + [(k, r['ct']) for k, r in pl.items() if r['part'] == 'K']
for lab, ct in T:
    S = sat[lab]['S']; cells = ",".join(f"{p}:{o}" for o in ('0', '1') for p in S[o])
    print(lab, ct, cells or "none")
PY
while read lab ct cells; do
  for s in K1 K2a K2b K3a K3b; do
    if [ "$cells" = none ]; then echo "T cells 0 pairs 0 hits 0" > outK/${lab}_$s.txt; else ./kc245 ${SC[$s]} $ct $cells > outK/${lab}_$s.txt; fi
  done
done < kjobs.txt
echo RUN245 DONE
