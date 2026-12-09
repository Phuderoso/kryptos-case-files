#!/usr/bin/env python3
"""Cycle 266 gate T: independent pure-Python recount for gm266 (no shared code).
feasible(): straight weighted union-find with offsets mod 26 over plain-letter and cipher-letter nodes, plus injectivity.
replay(): an S line's 97-letter text must carry the 24 crib letters and be consistent with SOME pair of permutations under
the line's key: union-find over all 97 positions (edge plain p_i -- cipher D_i with weight d_g(i)) has no cycle conflict and
no two distinct same-side letters at the same offset in one component."""
import struct
CR = 'EASTNORTHEASTBERLINCLOCK'; CI = list(range(21, 34)) + list(range(63, 74))
def keygen(pr, n=97):
    k = [int(c) for c in pr]; L = len(k)
    while len(k) < n: k.append((k[-L] + k[-L + 1]) % 10)
    return k
def perm(fn, q):
    if fn == '-': return list(range(97))
    with open(fn, 'rb') as f:
        f.seek(q * 194); return list(struct.unpack('<97h', f.read(194)))
def consistent(edges):
    """edges: (plainletter, cipherletter, d) meaning y(c) - x(p) = d mod 26"""
    par, off = {}, {}
    def pot(v):
        s = 0
        while par.setdefault(v, v) != v: s += off.get(v, 0); v = par[v]
        return v, s % 26
    for p, c, d in edges:
        a, b = ('p', p), ('c', c)
        ra, pa = pot(a); rb, pb = pot(b)
        if ra == rb:
            if (pb - pa - d) % 26: return False
        else:
            par[rb] = ra; off[rb] = (pa + d - pb) % 26
    seen = {}
    for v in list(par):
        r, o = pot(v); key = (r, v[0], o)
        if key in seen and seen[key] != v: return False
        seen[key] = v
    return True
def feasible(ct, S, ix, k, drop=None):
    e = []
    for t, i in enumerate(CI):
        if t == drop: continue
        e.append((CR[t], ct[S[i]], k[S[i] if ix else i]))
    return consistent(e)
def replay(ct, S, ix, pr, text):
    if len(text) != 97 or any(text[i] != CR[t] for t, i in enumerate(CI)): return False
    k = keygen(pr); return consistent([(text[i], ct[S[i]], k[S[i] if ix else i]) for i in range(97)])
if __name__ == '__main__':
    import sys, random
    mode = sys.argv[1]
    if mode == 'sample':   # sample CT permfile ix L q nprim seed listfile -> recount strict/onee on random primers + every listed F line
        ct, fn, ix, L, q, n, seed = sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), int(sys.argv[8])
        S = perm(fn, q); R = random.Random(seed); fs = fe = 0
        for _ in range(n):
            pr = str(R.randrange(10 ** L)).zfill(L); k = keygen(pr)
            a = feasible(ct, S, ix, k); b = a or any(feasible(ct, S, ix, k, t) for t in range(24))
            print('R', q, pr, int(a), int(b))
