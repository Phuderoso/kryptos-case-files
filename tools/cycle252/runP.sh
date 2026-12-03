#!/bin/bash
# PREREG252 Gate P + gate E. Each plant: gn252 on its row slice (row stride 2000, offset row % 2000) over rest252.bin; check237.py
# re-derives every H line (gate T); gate E: gn217 (unchanged) on the same slice, sorted outputs must be byte-identical.
export OMP_NUM_THREADS=8; mkdir -p P; : > P/summary.txt
while IFS=$'\t' read -r id scope ct qi dr ix x y f w seat pt; do
  [ ${#ct} -eq 97 ] || { echo "plant length != 97"; exit 1; }
  timeout 60 ./gn252 "$ct" $scope.bin themed144.bin themed144.bin rest252.bin 2000 $((qi%2000)) 100000 > P/p$id.txt
  timeout 120 ./gn217 "$ct" $scope.bin themed144.bin themed144.bin rest252.bin 2000 $((qi%2000)) 100000 > P/o$id.txt
  if cmp -s <(sort P/p$id.txt) <(sort P/o$id.txt); then E=SAME; else E=DIFF; fi
  echo "$ct" > P/ct$id.txt
  python3 check237.py P/ct$id.txt $scope.bin themed144.bin themed144.bin rest252.bin P/p$id.txt > P/c$id.tsv 2>P/c$id.err
  python3 - "$id" "$scope" "$qi" "$dr" "$ix" "$x" "$y" "$f" "$w" "$pt" "$E" <<'PY' >> P/summary.txt
import sys; a=sys.argv[1:]; pid,scope,qi,dr,ix,x,y,f,w,pt,E=a; ok=False; n=0
for l in open(f'P/c{pid}.tsv'):
    t=l.rstrip('\n').split('\t'); d=dict(kv.split('=') for kv in t[0].split()[1:]); n+=1
    same=(int(d['perm'])==int(qi) and int(d['X'])==int(x) and int(d['Y'])==int(y) and int(d['form'])==int(f)
          and int(d['w'])==int(w) and int(d['dir'])==int(dr) and int(d['ix'])==int(ix))
    if same and sum(a!=b for a,b in zip(t[6],pt))<=1: ok=True
print(pid, scope, 'lines', n, 'PASS' if ok else 'FAIL', 'E', E)
PY
done < plants252.tsv
echo "PASS $(grep -c ' PASS ' P/summary.txt) SAME $(grep -c 'E SAME' P/summary.txt)"
