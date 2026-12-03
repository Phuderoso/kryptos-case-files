#!/usr/bin/env bash
# Repro registrada do ciclo 248 (caso 234, PREREG248): subconjunto = o ciclo inteiro (~2 min).
# Sementes registradas: plantas 209822 (20), nulos 209823 (24 embaralhamentos). Roda em diretorio temporario.
set -euo pipefail
R="$(git rev-parse --show-toplevel)"
W="$(mktemp -d)"
cd "$W"
cp "$R"/tools/cycle248/{perms248.py,gen248.py,sc248.c} .
export PYTHONPATH="$R/tools"
# texto-fonte das plantas: so a linha K123pt de texts243.txt (identica a publicada; gen248 usa so ela)
python3 "$R/tools/carved_texts.py" > /dev/null
grep '^K123pt ' texts.txt > texts243.txt
python3 perms248.py build perms248.bin perms248.tsv | tail -1
echo "746413cd5e2dbb9b4cb125750a3c39e87dc5900f808ddc84d08a817e67676070  perms248.bin" | sha256sum -c -
gcc -O2 -w -o sc248 sc248.c
python3 gen248.py gen 209822 209823 texts248.tsv plants248.json
./sc248 perms248.bin texts248.tsv > hits248.tsv
python3 "$R/ci/check_c248.py" hits248.tsv plants248.json
