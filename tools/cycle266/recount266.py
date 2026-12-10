#!/usr/bin/env python3
"""Cycle 266 gate T (2) + (3): independent recount with check266.py (pure Python) against gm266 outputs.
usage: recount266.py SUP OUT  -> prints mismatch counts; writes OUT/recount266.txt"""
import os, sys, glob, random, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check266 as C
SUP, OUT = sys.argv[1], sys.argv[2]
K4 = open(os.path.join(SUP, 'k4.txt')).read().strip()
TX = {'K4': K4}
for l in open(os.path.join(SUP, 'nulls266.tsv')): n, s, ct = l.rstrip('\n').split('\t'); TX[n] = ct
PL = {l.split('\t')[0]: l.rstrip('\n').split('\t') for l in open(os.path.join(SUP, 'plants266.tsv'))}
for p, r in PL.items(): TX[p] = r[8]
log = open(os.path.join(OUT, 'recount266.txt'), 'w')
def say(*a):
    s = ' '.join(map(str, a)); print(s, flush=True); log.write(s + '\n')
mism = 0; checked = 0
# (2a) random primers, strict, direct L 6 / 7
for n in ('K4', 'NULL1', 'NULL2', 'P00', 'P08'):
    F = {(l.split()[3], l.split()[5]) for l in open(os.path.join(OUT, f'census_{n}_b.txt')) if l.startswith('F ')}
    for L in (6, 7):
        R = random.Random(266000 + L + sum(map(ord, n)))
        prs = [str(R.randrange(10 ** L)).zfill(L) for _ in range(2000)]
        Fl = sorted(p for (LL, p) in F if LL == str(L))
        prs += R.sample(Fl, min(200, len(Fl)))          # make sure feasible primers are in the sample too
        m = 0
        for pr in prs:
            py = C.feasible(TX[n], list(range(97)), 0, C.keygen(pr)); m += (py != ((str(L), pr) in F))
        say('T2a', n, 'L', L, 'primers', len(prs), 'mismatch', m); mism += m; checked += len(prs)
# (2b) every K4 F line at L 6-7 feasible in Python
F = [l.split() for l in open(os.path.join(OUT, 'census_K4_b.txt')) if l.startswith('F ')]
m = sum(not C.feasible(K4, list(range(97)), 0, C.keygen(r[5])) for r in F)
say('T2b K4 F lines', len(F), 'python-infeasible', m); mism += m; checked += len(F)
# (2c) frames: 20 frames x 100 primers (L 2) per (set, ix) for K4 and NULL1 vs single-frame gm266
for n in ('K4', 'NULL1'):
    for setn in ('bank', 'all'):
        fn = os.path.join(SUP, setn + '.bin')
        for ix in (0, 1):
            R = random.Random(266100 + ix + len(setn) + sum(map(ord, n)))
            qs = [20 * R.randrange(8000) for _ in range(20)]; py = gm = 0
            for q in qs:
                S = C.perm(fn, q)
                py += sum(C.feasible(TX[n], S, ix, C.keygen(str(p).zfill(2))) for p in range(100))
                o = subprocess.run([os.path.join(SUP, 'gm266'), 'census', TX[n], fn, n, str(ix), '2', '2', str(q), str(q + 1), '0', '0'],
                                   capture_output=True, text=True, check=True).stdout
                gm += int([l for l in o.splitlines() if l.startswith('H ')][0].split()[11])
            say('T2c', n, setn, 'ix', ix, 'frames', len(qs), 'python', py, 'gm266', gm); mism += (py != gm); checked += 1
# (3) replay of every annealed text
bad = tot = 0
for f in sorted(glob.glob(os.path.join(OUT, 'sa_*.txt')) + glob.glob(os.path.join(OUT, 'deep_*.txt'))):
    for l in open(f):
        r = l.split()
        if not l.startswith('S ') or len(r) < 8: continue
        n = r[1].split('_')[0] if not r[1].startswith('deep_') else 'K4'
        tot += 1; bad += not C.replay(TX[n], list(range(97)), 0, r[5], r[7])
say('T3 replay', tot, 'failures', bad)
say('GATE_T', 'PASS' if mism == 0 and bad == 0 else 'FAIL', 'mismatches', mism, 'replay_failures', bad)
