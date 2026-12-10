#!/usr/bin/env python3
"""CI (reduced) for cycle 269 / case 252 (I-422, fold-partner key): compiles tools/cycle269/fold269.c (unchanged), reruns the K4 census
without the quadgram table (strict / one-wrong / determined counts), the first three registered nulls, the 26 registered plants (each planted
configuration must be among the strict / one-wrong hits) and a 300-config Python recount on K4 (recount269.py). The quadgram statistics (Part H) need
qg.bin (hash only, data/cycle269/SHA256SUMS.raw). Output must equal data/cycle269/ci269_ref.txt."""
import os, re, subprocess, sys, tempfile
R = os.path.abspath(sys.argv[1]); T = os.path.join(R, 'tools', 'cycle269')
W = tempfile.mkdtemp(); FB = os.path.join(W, 'fold269')
subprocess.check_call(['gcc', '-O2', '-fopenmp', '-o', FB, os.path.join(T, 'fold269.c')])
env = dict(os.environ, OMP_NUM_THREADS='4')
def run(ct, label): return subprocess.run([FB, 'run', ct, '-', label], capture_output=True, text=True, env=env, check=True).stdout
k4 = open(os.path.join(R, 'data', 'cycle264', 'k4.txt')).read().strip()
o = run(k4, 'K4'); print([l for l in o.splitlines() if l.startswith('SUM')][0])
for l in open(os.path.join(T, 'nulls269.tsv')).read().splitlines()[:3]:
    p = l.split('\t'); o = run(p[2], p[0]); s = [l for l in o.splitlines() if l.startswith('SUM')][0].split()
    print(p[0], 'strict', s[s.index('strict') + 1], 'oneW', s[s.index('oneW') + 1], 'maxm', s[s.index('maxm') + 1])
SRCN = ['S1', 'S2', 'S3a', 'S3b']; CPN = ['V', 'B', 'VB']; rec = 0; n = 0
for l in open(os.path.join(T, 'plants269.tsv')):
    p = l.rstrip('\n').split('\t'); n += 1; kind, src, cp = p[2], int(p[3]), int(p[4]); limit = 0 if kind == 'strict' else 1
    want = f' {SRCN[src]} {CPN[cp]} ap{p[5]} ak{p[6]} ac{p[7]} d{p[8]} '; norm = lambda s: {tuple(sorted(map(int, x.split(':')))) for x in s} if src < 2 else s
    found = False
    for h in run(p[14], p[0]).splitlines():
        if h.startswith('HIT') and want in h and int(re.search(r'mism(\d+)', h).group(1)) <= limit and norm(h.split('pairs=')[1].split(',')) == norm(p[16].split(',')): found = True
    rec += found
print('plants recovered', rec, 'of', n)
r = subprocess.run([sys.executable, os.path.join(T, 'recount269.py'), FB, k4, '209972', '300'], capture_output=True, text=True, check=True).stdout.strip().splitlines()[-1]
print(r)
