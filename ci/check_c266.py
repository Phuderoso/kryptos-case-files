#!/usr/bin/env python3
"""CI (reduced) for cycle 266 / case 251 (I-527, Gromark with both alphabets arbitrary): compiles tools/cycle266/gm266.c
(unchanged), reruns K4's direct census at L 2-6 (strict and one-error) and the 16 direct plants' census at their L (true primer
must be in the F lines), then the pure-Python recount (check266.py) of 300 random L 6 primers on K4 against gm266, and the replay
of K4's ten deep-stage texts (data/cycle266/deep266.txt). Frames (bank.bin / all.bin), L 7-8, the annealer and the nulls: hash
only (data/cycle266/SHA256SUMS.raw; committed files: data/cycle266/SHA256SUMS). Output must equal data/cycle266/ci266_ref.txt."""
import os, random, subprocess, sys, tempfile
R = os.path.abspath(sys.argv[1]); T = os.path.join(R, 'tools', 'cycle266'); sys.path.insert(0, T)
import check266 as C
W = tempfile.mkdtemp(); GM = os.path.join(W, 'gm266')
subprocess.check_call(['gcc', '-O2', '-fopenmp', '-o', GM, os.path.join(T, 'gm266.c'), '-lm'])
env = dict(os.environ, OMP_NUM_THREADS='2')
k4 = open(os.path.join(R, 'data', 'cycle264', 'k4.txt')).read().strip()
o = subprocess.run([GM, 'census', k4, '-', 'K4', '0', '2', '6', '0', '1', '1', '1'], capture_output=True, text=True, env=env, check=True).stdout
for l in o.splitlines():
    if l.startswith('H '): print(l)
F6 = {l.split()[5] for l in o.splitlines() if l.startswith('F ') and l.split()[3] == '6'}
for l in open(os.path.join(T, 'plants266.tsv')):
    p = l.rstrip('\n').split('\t')
    if p[1] != '-' or p[7] != 'strict': continue
    q = subprocess.run([GM, 'census', p[8], '-', p[0], '0', p[4], p[4], '0', '1', '0', '1'], capture_output=True, text=True, env=env, check=True).stdout
    print(p[0], 'L' + p[4], 'true primer', 'found' if any(x.split()[5] == p[5] for x in q.splitlines() if x.startswith('F ')) else 'MISSING')
rng = random.Random(266266); mism = 0
for _ in range(300):
    pr = str(rng.randrange(10 ** 6)).zfill(6); mism += C.feasible(k4, list(range(97)), 0, C.keygen(pr)) != (pr in F6)
print('python recount K4 L6 300 primers mismatches', mism, '; F lines', len(F6))
bad = n = 0
for l in open(os.path.join(R, 'data', 'cycle266', 'deep266.txt')):
    r = l.split(); n += 1; bad += not C.replay(k4, list(range(97)), 0, r[5], r[7])
print('replay deep texts', n, 'failures', bad)
