#!/usr/bin/env bash
# Repro registrada do ciclo 251 (caso 236, PREREG251): subconjunto REDUZIDO (~5 s).
# As buscas gn217 precisam de alpha.bin / bank.bin / all.bin / themed144.bin (suporte fora do repo, ~66 MB): NAO reexecutadas aqui.
# Reexecuta: (1) lista congelada: keys251.bin.gz / keys251.tsv.gz com sha registrada, prefixo tier B (keys251b.bin) com sha registrada,
# e cada janela igual a janela de mesmo rotulo gerada por keys251.py sem listas anteriores (ci/check_c251.py);
# (2) nulos: mknull251.py (sementes 209829-209834) identico a nulls251.tsv; (3) adendo do caso 235: hsbias251.py identico a
# data/cycle251/hsbias251.txt (semente 209826; plataforma de referencia Linux x86_64, regra 8 do README;
# compara com ci/cmp_float.py / I-441: deriva de 15a casa do OpenBLAS DYNAMIC_ARCH e PLATFORM-DRIFT, nao falha).
set -euo pipefail
R="$(git rev-parse --show-toplevel)"
T="$R/tools/cycle251"
W="$(mktemp -d)"
cd "$W"
gunzip -c "$T/keys251.bin.gz" > keys251.bin
gunzip -c "$T/keys251.tsv.gz" > keys251.tsv
echo "88bd88c2f517c6270c0e8dfda5badec7ebfa1890748a2e65ffb4155486fc9f31  keys251.bin" | sha256sum -c -
echo "e59294014c6119fb72c24b6ad4dbc56414f2dc3d4860c7329a8dae46a0bd8835  keys251.tsv" | sha256sum -c -
head -c $((11940*97)) keys251.bin > keys251b.bin
echo "8b0bc9e5c473f8dc2b1bc48cd17a3d20d05df51e0fa1ea0e85246cd9c1866533  keys251b.bin" | sha256sum -c -
mkdir sup && cd sup
cp "$T/keys251.py" "$R/tools/cycle239/conway_table.py" "$R/data/cycle239/las_wiki.txt" .
python3 keys251.py > keys251_superset.log
cd ..
python3 "$R/ci/check_c251.py" keys251.bin keys251.tsv sup/keys251.bin sup/keys251.tsv
printf '%s' OBKRUOXOGHULBSOLIFBBWFLRVQQPRNGKSSOTWTQSJQSSEKZZWATJKLUDIAWINFBNYPVTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR > k4.txt
python3 "$T/mknull251.py"
cmp nulls251.tsv "$T/nulls251.tsv"
python3 "$T/hsbias251.py" "$R" > hsbias251.txt
python3 "$R/ci/cmp_float.py" hsbias251.txt "$R/data/cycle251/hsbias251.txt"
echo "c251 OK (REDUZIDO): lista congelada integra (67.128 janelas, tier B 11.940), nulos identicos, hsbias251 identico. Buscas gn217 nao reexecutadas (suporte fora do repo)."
