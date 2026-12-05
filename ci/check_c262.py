#!/usr/bin/env python3
"""CI (reduced) for cycle 262 / case 247: reruns au262.py / ex262.c (unchanged): gates G-DP and G-T1 (200 draws per stratum),
gate R on the first 2,000 stored replicates per stratum (data/cycle262/support/null255.npz), A1 S1 exact over p 5-10,
A2 S2 exact at p 5, B1 exact, B2 on the first 2,000 permutations (209904). S3 p 6, A3 and the B controls: hash only.
Prints a text that must match data/cycle262/ci262_ref.txt."""
import math, os, subprocess, sys
import numpy as np
R = sys.argv[1]; T = os.path.join(R, 'tools', 'cycle262')
subprocess.run(['gcc', '-O2', '-fopenmp', '-o', os.path.join(T, 'ex262'), os.path.join(T, 'ex262.c'), '-lm'], check=True)
sys.path.insert(0, T)
import au262 as A
F, C = A.F, A.C
fam = F.Fam(F.POS, F.a2i(F.CRIB)); ct0 = F.a2i(F.K4).astype(np.int64)
TK = float(fam.score(ct0[None, :].astype(np.int16))[0][0]); print(f"K4 T1 {TK:.9f}")
ok = True
for form, X in [('vig', A.AZ), ('beau', A.AZ), ('q3', A.KAX)]:
    for p in (2, 3):
        a = A.ex('exact', form, p, X, TK); b = A.ex('brute', form, p, X, TK); ok &= (a['ge'], a['l11']) == (b['ge'], b['l11'])
print(f"G-DP {'PASS' if ok else 'FAIL'}")
rng = np.random.default_rng(A.SEEDS['smoke']); gt = True
for s in C.PRIMARY:
    p, K, X = C.params(rng, s, 200)
    ct = np.zeros((200, 97), np.int64); ct[:, C.POS] = C.encrypt(s, p, K, X, C.POS, np.tile(C.PT, (200, 1)))
    Tc, Lc = A.cscore(A.FORMS[s], list(zip(p, X, K))); gt &= bool(np.all(np.abs(fam.score(ct.astype(np.int16))[0] - Tc) < 1e-9))
print(f"G-T1 {'PASS' if gt else 'FAIL'}")
reg = A.regen_params(); st = np.load(A.NULL255)
for s in C.PRIMARY:
    p, K, X = reg[s]; Tc, Lc = A.cscore(A.FORMS[s], list(zip(p[:2000], X[:2000], K[:2000])))
    print(f"R {s} k {int(np.sum(Tc >= TK - 1e-9))} {'PASS' if np.max(np.abs(Tc - st[s][:2000, 0])) < 1e-4 and np.all(Lc == st[s][:2000, 3]) else 'FAIL'}")
e = [A.ex('exact', 'vig', p, A.AZ, TK)['P_ge'] for p in range(5, 11)]; print(f"A1 S1 exact {np.mean(e):.9f}")
print(f"A2 S2 p5 exact {A.ex('brute', 'beau', 5, A.AZ, TK)['P_ge']:.9f}")
print(f"B1 hyper {A.hyper_tail(24, 11, 10, 9):.9f} size {A.hyper_tail(24, 11, 10, 5):.6f}")
d0 = (ct0[F.POS] - F.a2i(F.CRIB)) % 26; D = A.perm_null(fam, d0, np.random.default_rng(A.SEEDS['perm']), 2000)
print(f"B2 first 2000: k {int(np.sum(D >= TK - 1e-9))} size {int(np.sum(D >= 3.92))}")
