#!/usr/bin/env python3
"""Cycle 253 POST HOC (not in PREREG253, descriptive only): is the F1 letter-set signal a region effect?
N3: crib plaintext letters permuted WITHIN each crib (EASTNORTHEAST seats among themselves, BERLINCLOCK among themselves),
CT fixed, 20,000 replicates, seed 209849. Also the region split of small seats (|d| <= 2) with a Fisher exact test."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fp253 as F
pt = F.a2i(F.CRIB); ct0 = F.a2i(F.K4); fam = F.Fam(F.POS, pt)
d = (ct0[F.POS] - pt) % 26; d = np.where(d >= 13, d - 26, d); sm = np.abs(d) <= 2
a, b = int(sm[:13].sum()), int(sm[13:].sum())
def fisher(a, n1, b, n2):
    tot = a + b; N = n1 + n2
    pr = lambda x: math.comb(n1, x) * math.comb(n2, tot - x) / math.comb(N, tot)
    p0 = pr(a); return sum(pr(x) for x in range(max(0, tot - n2), min(tot, n1) + 1) if pr(x) <= p0 + 1e-15)
print(f"region split |d|<=2: EASTNORTHEAST {a}/13, BERLINCLOCK {b}/11, Fisher two-sided p {fisher(a, 13, b, 11):.4f}")
for lo, hi, nm in ((0, 13, 'EASTNORTHEAST'), (13, 24, 'BERLINCLOCK')):
    kr = set(F.a2i('KRYPTOS').tolist()); s = range(lo, hi)
    k = [i for i in s if pt[i] in kr]; o = [i for i in s if pt[i] not in kr]
    print(f"  {nm}: KRYPTOS letters {sum(sm[i] for i in k)}/{len(k)}, others {sum(sm[i] for i in o)}/{len(o)}")
T1 = fam.score(ct0[None, :])[0][0]
rng = np.random.default_rng(209849); N = 20000; out = []
for s0 in range(0, N, 2000):
    bb = min(2000, N - s0)
    p1 = np.argsort(rng.random((bb, 13)), axis=1); p2 = 13 + np.argsort(rng.random((bb, 11)), axis=1)
    perm = np.concatenate([p1, p2], axis=1)
    out.append(fam.score(np.tile(ct0, (bb, 1)), E=(fam.E[perm], pt[perm]))[0])
D = np.concatenate(out)
print(f"N3 within-crib permutation ({N} reps, seed 209849): K4 T1 {T1:.4f}, p_fw {(1 + int(np.sum(D >= T1 - 1e-12))) / (N + 1):.5f}, null 95% {np.quantile(D, 0.95):.3f}")
