#!/usr/bin/env python3
"""Cycle 266 (post hoc, declared): exact packing check for annealer lines with score -98 (no starting alphabet pair found).
The census tests consistency and injectivity INSIDE each crib component; a full solution also needs one shift per component such
that no two letters on the same side share an index (a packing). This does an exhaustive backtracking search over the shifts.
usage: pack266.py SUP OUT -> one line per -98 config: PACKABLE / UNPACKABLE"""
import os, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check266 as C
SUP, OUT = sys.argv[1], sys.argv[2]
TX = {'K4': open(os.path.join(SUP, 'k4.txt')).read().strip()}
for l in open(os.path.join(SUP, 'nulls266.tsv')): n, s, ct = l.rstrip('\n').split('\t'); TX[n] = ct
for l in open(os.path.join(SUP, 'plants266.tsv')): r = l.rstrip('\n').split('\t'); TX[r[0]] = r[8]
def comps(ct, pr):
    k = C.keygen(pr); par, off = {}, {}
    def pot(v):
        s = 0
        while par.setdefault(v, v) != v: s += off.get(v, 0); v = par[v]
        return v, s % 26
    for t, i in enumerate(C.CI):
        a, b = ('p', C.CR[t]), ('c', ct[i]); ra, pa = pot(a); rb, pb = pot(b)
        if ra != rb: par[rb] = ra; off[rb] = (pa + k[i] - pb) % 26
    G = {}
    for v in list(par):
        r, o = pot(v); G.setdefault(r, []).append((v[0], o))
    return list(G.values())
def packable(cs):
    cs = sorted(cs, key=len, reverse=True); occ = {'p': set(), 'c': set()}
    def rec(j):
        if j == len(cs): return True
        for s in range(26 if j else 1):
            cells = [(side, (o + s) % 26) for side, o in cs[j]]
            if any(c in occ[side] for side, c in cells) or len(set(cells)) < len(cells): continue
            for side, c in cells: occ[side].add(c)
            if rec(j + 1): return True
            for side, c in cells: occ[side].discard(c)
        return False
    return rec(0)
n = u = 0
for f in sorted(glob.glob(os.path.join(OUT, 'sa_*.txt'))):
    for l in open(f):
        r = l.split()
        if l.startswith('S ') and float(r[6]) < -90:
            t = r[1].split('_')[0]; ok = packable(comps(TX[t], r[5])); n += 1; u += not ok
            print(r[1], len(comps(TX[t], r[5])), 'components', 'PACKABLE' if ok else 'UNPACKABLE')
print('PACK', n, 'configs with -98;', u, 'UNPACKABLE (exact),', n - u, 'PACKABLE (annealer start failure)')
