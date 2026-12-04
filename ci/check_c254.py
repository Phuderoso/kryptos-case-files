#!/usr/bin/env python3
"""CI (reduced) for cycle 254 / case 239: compiles tools/cycle254/sw254.c (unchanged), builds a SYNTHETIC 86,731-alphabet bank (deterministic
splitmix Fisher-Yates, seed 254; the real alpha.bin is outside the repo) plus the real themed144.bin (data/cycle254/support), then runs on that scope:
K4 eval, the 20 + 10 plants' first of each kind (P0, E0 via plants254.py), the independent pure-Python cell recount of K4's argmax cells, and the first 20
replicates of N1 (209851) and N2 (209852). Prints a text that must match data/cycle254/ci254_ref.txt (ci/cmp_float.py).
The registered numbers (K4 T 7.330933, p_fw 0.224 / 0.228) need alpha.bin and are NOT reproduced here: hash only."""
import os, subprocess, sys, gzip, tempfile
R = sys.argv[1]; T = os.path.join(R, 'tools', 'cycle254'); sys.path.insert(0, T)
from common254 import *
W = tempfile.mkdtemp()
subprocess.run(['gcc', '-O2', '-w', '-o', f'{W}/sw254', f'{T}/sw254.c', '-lm'], check=True)
open(f'{W}/themed144.bin', 'wb').write(gzip.open(os.path.join(R, 'data/cycle254/support/themed144.bin.gz')).read())
M = (1 << 64) - 1; st = [254]
def sm():
    st[0] = (st[0] + 0x9e3779b97f4a7c15) & M; z = st[0]
    z = ((z ^ (z >> 30)) * 0xbf58476d1ce4e5b9) & M; z = ((z ^ (z >> 27)) * 0x94d049bb133111eb) & M; return z ^ (z >> 31)
out = bytearray()
for _ in range(NA):
    a = list(range(26))
    for i in range(25, 0, -1):
        j = sm() % (i + 1); a[i], a[j] = a[j], a[i]
    out += bytes(a)
open(f'{W}/alpha.bin', 'wb').write(out)
run = lambda *a: subprocess.run([f'{W}/sw254'] + list(a), capture_output=True, text=True, check=True).stdout
A, TH = f'{W}/alpha.bin', f'{W}/themed144.bin'
print("synthetic bank sha-free check: first alphabet", ''.join(chr(65 + c) for c in out[:26]))
print("K4 on synthetic bank:"); print(run('eval', A, TH, K4).strip())
AL, THl = load(A, NA), load(f'{W}/themed144.bin', NT); ct4 = [ord(c) - 65 for c in K4]
for w, l in enumerate(run('eval', A, TH, K4).splitlines()[1:5]):
    t = l.split(); print(f"recount w{w}: python {cell_h(AL, THl, ct4, int(t[5]), int(t[7]), int(t[9]), w)} C {t[3]}")
subprocess.run(['python3', f'{T}/plants254.py', A, TH, f'{W}/pl.tsv'], check=True)
for line in open(f'{W}/pl.tsv'):
    t = line.rstrip('\n').split('\t')
    if t[0] in ('P0', 'E0'):
        print(t[0], "planted map", t[2], "k", t[3], "wp", t[4], "->"); print(run('eval', A, TH, t[6]).splitlines()[0])
for kind, seed in (('N1', 209851), ('N2', 209852)):
    print(kind, "first 20:"); print(run('null', A, TH, K4, kind, str(seed), '0', '20').strip())
