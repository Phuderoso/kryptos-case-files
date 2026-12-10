#!/usr/bin/env python3
"""Cycle 266 (case 251) analysis by the PREREG266 rules. usage: analyze266.py SUP OUT -> summary266.txt (stdout)"""
import os, sys, glob, statistics
SUP, OUT = sys.argv[1], sys.argv[2]
TSTAR = -4.60
NUL = ['NULL%d' % i for i in range(1, 7)]
PL = [l.rstrip('\n').split('\t') for l in open(os.path.join(SUP, 'plants266.tsv'))]
def H(fn):
    return {(r[3], r[1]): r for r in (l.split() for l in open(fn)) if l.startswith('H ')} if os.path.exists(fn) else {}
def hl(n):
    d = {}
    for part in 'abc':
        for l in open(os.path.join(OUT, f'census_{n}_{part}.txt')) if os.path.exists(os.path.join(OUT, f'census_{n}_{part}.txt')) else []:
            if l.startswith('H '): r = l.split(); d[int(r[3][1:])] = (int(r[11]), int(r[13]))
    return d
print('# Part D: direct census (strict / one-error), K4 vs 6 nulls')
C = {n: hl(n) for n in ['K4'] + NUL}
for L in range(2, 9):
    for mode, j in (('strict', 0), ('onee', 1)):
        if C['K4'][L][j] < 0: continue
        k = C['K4'][L][j]; nv = [C[n][L][j] for n in NUL]
        lab = 'EXACT-EXCL' if k == 0 else 'INSUFFICIENT-DISCRIMINATION'
        rank = sum(v <= k for v in nv)
        print(f'D L{L} {mode:6s} K4 {k:>8} nulls {nv} nulls_with_fits {sum(v > 0 for v in nv)}/6 K4_rank_low {rank}/6 -> {lab}')
print('# Part P: behind the frames (every 20th frame)')
for setn, nfr in (('bank', '8254'), ('all', '8290')):
    for ix in (0, 1):
        for L, modes in ((2, ('strict', 'onee')), (3, ('strict',))):
            rows = {}
            for n in ['K4'] + NUL:
                for l in open(os.path.join(OUT, f'frames_{n}_{setn}_ix{ix}_L{L}.txt')):
                    if l.startswith('H '): r = l.split(); rows[n] = (int(r[11]), int(r[13]), int(r[15]), int(r[17]))
            for mode in modes:
                j = 0 if mode == 'strict' else 1
                k = rows['K4'][j]; nv = [rows[n][j] for n in NUL]; fk = rows['K4'][2 + j]; fn_ = [rows[n][2 + j] for n in NUL]
                lab = 'EXACT-EXCL' if k == 0 else 'INSUFFICIENT-DISCRIMINATION'
                print(f'P {setn} ix{ix} L{L} {mode:6s} frames {nfr} K4 fits {k} (frames {fk}) nulls fits {min(nv)}..{max(nv)} (frames {min(fn_)}..{max(fn_)}) -> {lab}')
print('# Census controls')
ok = 0
for p in PL[:16]:
    F = {(l.split()[3], l.split()[5]) for l in open(os.path.join(OUT, f'census_{p[0]}_b.txt')) if l.startswith('F ')}
    ok += (p[4], p[5]) in F
print(f'C direct plants true primer in F: {ok}/16')
ok = 0; det = []
for p in PL[16:20]:
    FE = {(l.split()[0], l.split()[3], l.split()[5]) for l in open(os.path.join(OUT, f'census_{p[0]}_b.txt')) if l[:2] in ('F ', 'E ')}
    hit = [t for t in ('F', 'E') if (t, p[4], p[5]) in FE]; ok += bool(hit); det.append(f'{p[0]}:{"".join(hit) or "-"}')
print(f'C one-error plants true primer in F or E: {ok}/4 ({" ".join(det)})')
ok = 0
for p in PL[20:24]:
    L = [l.split() for l in open(os.path.join(OUT, f'frames_{p[0]}.txt')) if l.startswith('F ')]
    ok += any(r[4] == p[2] and r[5] == p[5] for r in L)
print(f'C frame plants found on own frame: {ok}/4')
print('# Part E: English step, direct L 6-7 (T* = %.2f)' % TSTAR)
S = {}
for f in glob.glob(os.path.join(OUT, 'sa_*.txt')):
    for l in open(f):
        r = l.split()
        if l.startswith('S ') and len(r) == 8 and len(r[7]) == 97: S[r[1]] = (float(r[6]), r[7])
gs = 0
for p in PL[:16]:
    sc, tx = S.get(f'{p[0]}_L{p[4]}_{p[5]}', (-99, ''))
    agree = sum(a == b for a, b in zip(tx, p[9])); hit = sc >= TSTAR and agree >= 90; gs += hit
    print(f'S {p[0]} L{p[4]} {p[6]} score {sc:.4f} agree {agree}/97 {"FOUND" if hit else "missed"}')
print(f'GATE_S {gs}/16 {"PASS" if gs >= 12 else "FAIL"}')
pool = {6: [], 7: []}
for k, (sc, tx) in S.items():
    n, L = k.split('_')[0], int(k.split('_')[1][1:])
    if n in NUL: pool[L].append(sc)
allp = pool[6] + pool[7]; nf = sum(s >= TSTAR for s in allp)
print(f'GATE_F null pool {len(allp)} scores, >= T*: {nf} -> {"PASS" if nf == 0 and len(allp) == 960 else "FAIL" if nf else "INCOMPLETE"}')
def mw(a, b):  # P(a > b) + 0.5 P(a == b)
    import bisect
    bs = sorted(b); s = 0.0
    for x in a: s += bisect.bisect_left(bs, x) + 0.5 * (bisect.bisect_right(bs, x) - bisect.bisect_left(bs, x))
    return s / (len(a) * len(b))
expect = {6: 412, 7: 3834}
for L in (6, 7):
    k4 = sorted(((sc, k, tx) for k, (sc, tx) in S.items() if k.startswith(f'K4_L{L}_')), reverse=True)
    nl = sorted(pool[L]); q = lambda a, f: a[min(len(a) - 1, int(f * len(a)))]
    print(f'E L{L} K4 primers annealed {len(k4)}/{expect[L]}; K4 max {k4[0][0]:.4f} ({k4[0][1]}); K4 median {statistics.median([x[0] for x in k4]):.4f}; '
          f'null pool n {len(nl)} median {statistics.median(nl):.4f} q99 {q(nl, .99):.4f} max {nl[-1]:.4f}; AUC(K4>null) {mw([x[0] for x in k4], nl):.3f}')
    for sc, k, tx in k4[:5]: print(f'E L{L} top {k} {sc:.4f} {tx}')
    lab = 'CANDIDATE' if k4[0][0] >= TSTAR else ('NO-SIGNAL' if gs >= 12 and nf == 0 and len(k4) == expect[L] else 'INSUFFICIENT-DISCRIMINATION' if gs < 12 or nf else 'INCOMPLETE')
    print(f'E L{L} -> {lab}')
for f in sorted(glob.glob(os.path.join(OUT, 'deep_*.txt'))):
    for l in open(f):
        if l.startswith('S '): r = l.split(); print(f'DEEP {r[1]} {r[6]} {r[7]}')
