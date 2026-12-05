#!/usr/bin/env python3
"""CI (reduced) for cycle 264 / case 249: Part E on the carved texts only (the two books are not in the repo).
Rebuilds the 14 spaced carved texts with tools/cycle264/rktexts264.py's strings (unchanged), compiles rk264.c, runs K4 and the
8 exact plants whose key source is a carved text through the four scopes with a dummy (all-zero) qg27 table (Part H is not
rerun), and prints per-text totals and whether each plant's planted line is found. Must match data/cycle264/ci264_ref.txt."""
import os, subprocess, sys, tempfile
R = os.path.abspath(sys.argv[1]); T = os.path.join(R, 'tools', 'cycle264'); sys.path.insert(0, T)
import rktexts264 as RT
W = tempfile.mkdtemp(); os.chdir(W)
with open('texts.txt', 'w') as f:
    for n, t in RT.carved.items():
        t = RT.sp(t) + '_'; f.write(f'{n}\t{t}\n{n}_rev\t{t[-2::-1]}_\n')
open('qg0.bin', 'wb').write(b'\0' * (27 ** 4 * 4))
subprocess.check_call(['gcc', '-O2', '-fopenmp', '-o', 'rk264', os.path.join(T, 'rk264.c')])
A = os.path.join(R, 'data', 'cycle264', 'scopes')
import gzip
open('alpha.bin', 'wb').write(gzip.open(os.path.join(R, 'data', 'cycle255', 'support', 'alpha.bin.gz')).read())
def scopes():
    al = os.path.join(W, 'alpha.bin'); th, ak = (os.path.join(A, x) for x in ('themed144.bin', 'azka.bin'))
    return {'S1': (al, al, 'eq'), 'S2': (th, th, 'all'), 'S3a': (al, ak, 'all'), 'S3b': (ak, al, 'all')}
def run(ct):
    out = {}
    for sc, (x, y, m) in scopes().items():
        out[sc] = subprocess.run(['./rk264', ct, x, y, m, 'texts.txt', 'qg0.bin', '100000', '0'], capture_output=True, text=True,
                                 env=dict(os.environ, OMP_NUM_THREADS='3'), check=True).stdout.splitlines()
    return out
k4 = open(os.path.join(R, 'data', 'cycle264', 'k4.txt')).read().strip()
for sc, L in run(k4).items(): print('K4', sc, [l for l in L if l.startswith('T ')][0])
for l in open(os.path.join(T, 'plants264.tsv')):
    pid, scope, x, y, g, f, M, nb, src, o, es, ct = l.rstrip('\n').split('\t')
    if int(pid) >= 10 or src.split('_rev')[0] not in RT.carved: continue
    sc = scope if scope != 'S3' else ('S3a' if int(y) < 2 and int(x) >= 2 else 'S3b')
    want = ' '.join(['S', g, f, x, y, M, nb, src, o, '1' if int(es) >= 0 else '0', es])
    L = run(ct)[sc]
    print('P' + pid, sc, 'found' if want in L else 'MISSING', [l for l in L if l.startswith('T ')][0])
