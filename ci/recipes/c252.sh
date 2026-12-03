#!/usr/bin/env bash
# Repro registrada do ciclo 252 (caso 237, PREREG252): subconjunto REDUZIDO (~5 s).
# As buscas K4 / nulos / plantas precisam de bank.bin / all.bin / themed144.bin (suporte fora do repo): NAO reexecutadas (so hash).
# Reexecuta: (1) rest252.bin = janelas 11.940-67.127 de keys251.bin (sha registrada); (2) nulos: mknull252.py identico a nulls252.tsv
# (inclui o texto do smoke 209836); (3) gate E num cenario sintetico sem suporte (ci/check_c252.py: 40 decimacoes, A-Z / KRYPTOS,
# 2.000 janelas, uma planta Beaufort): gn252 e gn217 (inalterado) com saidas ordenadas identicas, contendo a celula plantada.
set -euo pipefail
R="$(git rev-parse --show-toplevel)"
T="$R/tools/cycle252"
W="$(mktemp -d)"
cd "$W"
gunzip -c "$R/tools/cycle251/keys251.bin.gz" > keys251.bin
echo "88bd88c2f517c6270c0e8dfda5badec7ebfa1890748a2e65ffb4155486fc9f31  keys251.bin" | sha256sum -c -
tail -c +$((11940*97+1)) keys251.bin > rest252.bin
echo "965168617b30cd2c8fea9004e587f904e9ea26c7d5e95966080912a3bf648d79  rest252.bin" | sha256sum -c -
printf '%s' OBKRUOXOGHULBSOLIFBBWFLRVQQPRNGKSSOTWTQSJQSSEKZZWATJKLUDIAWINFBNYPVTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR > k4.txt
cp "$T/smoke252.txt" .
python3 "$T/mknull252.py"
cmp nulls252.tsv "$T/nulls252.tsv"
gcc -O2 -w -fopenmp -o gn252 "$T/gn252.c"
gcc -O2 -w -fopenmp -o gn217 "$R/tools/cycle217/gn217.c"
python3 "$R/ci/check_c252.py" rest252.bin "$R/tools/cycle232/k123_eng.txt" > expected.txt
CT=$(cat fx_ct.txt)
./gn252 "$CT" fx_perm.bin fx_alpha.bin fx_alpha.bin fx_keys.bin 1 0 100000 | sort > new.txt
./gn217 "$CT" fx_perm.bin fx_alpha.bin fx_alpha.bin fx_keys.bin 1 0 100000 | sort > old.txt
cmp new.txt old.txt
grep -qxF "$(cat expected.txt)" new.txt
echo "c252 OK (REDUZIDO): rest252 integro (55.188 janelas), nulos identicos, gate E sintetico gn252 == gn217 com a planta achada. Buscas nos bancos nao reexecutadas (suporte fora do repo)."
