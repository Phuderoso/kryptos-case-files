#!/usr/bin/env python3
"""CI (reduced) for cycle 257 / case 242: reruns ld257.py functions (tool unchanged) without the support bank:
gate GB (forward = brute force, seed 209878), K4 direct (identity-frame) loads AZ / KA at w 0-3, part B cell AZ q 0.2
in full (N0 209872, N1 209873, 200 plants 209874, the registered run's first cell), C1 in full (209877) and
C2 period 1 (209876, first cell of the registered stream). Prints a text that must match data/cycle257/ci257_ref.txt."""
import os, sys
import numpy as np
R = sys.argv[1]
sys.path.insert(0, os.path.join(R, 'tools', 'cycle257'))
import ld257 as L
pi, T = L.trigram_lm(); ct4 = L.a2i(L.K4)
lf, lb = L.brute_check(L.emis('AZ', 0.33, 2), pi, T, np.random.default_rng(L.SEEDS['smoke'])); print(f"GB {lf:.9f} {lb:.9f}")
I = np.arange(97)[None, :]
for a in ('AZ', 'KA'): print(f"direct load {a} {L.loads(ct4, I, a)[0].tolist()}")
N0 = np.random.default_rng(L.SEEDS['B_N0']).integers(0, 26, (L.NB0, 97)); r1 = np.random.default_rng(L.SEEDS['B_N1'])
N1 = np.tile(ct4, (L.NB1, 1))
for r in range(L.NB1): N1[r, L.NONCRIB] = ct4[L.NONCRIB][r1.permutation(len(L.NONCRIB))]
rp = np.random.default_rng(L.SEEDS['B_plants'])
E = L.emis('AZ', 0.2, 2); s4 = L.stat(ct4[None, :], E, pi, T)[0]; s0 = L.stat(N0, E, pi, T); s1 = L.stat(N1, E, pi, T)
sp = L.stat(L.sparse_plants(rp, L.NBP, 'AZ', 0.2, 2), E, pi, T); c0 = np.quantile(s0, .95)
print(f"B AZ q0.2: K4 {s4:.6f} N0 q95 {c0:.6f} pN0 {(1 + int((s0 >= s4).sum())) / 2001:.6f} pN1 {(1 + int((s1 >= s4).sum())) / 2001:.6f} power {np.mean(sp > c0):.6f}")
rc = np.random.default_rng(L.SEEDS['C1']); Z = np.array([rc.permutation(ct4) for _ in range(L.NC1)]); m4 = L.near_mask(ct4); mz = L.near_mask(Z)
print("C1 " + ' '.join(f"{p}:{int(L.resid_cover(m4, p))}/{(1 + int((L.resid_cover(mz, p) >= L.resid_cover(m4, p)).sum())) / 10001:.6f}" for p in range(2, 27)))
fam = L.F.Fam(L.F.POS, L.PTC.astype(np.int16)); t4 = float(fam.score(ct4[None, :])[0][0]); L.C.PMIN = L.C.PMAX = 1
Tn, H = L.C.sample(fam, np.random.default_rng(L.SEEDS['C2']), 'S1', L.NC2)
print(f"C2 p1 S1: T1 K4 {t4:.6f} pT1 {(1 + int((Tn >= t4 - 1e-9).sum())) / 2001:.6f} load share {np.mean(H[:, 2] >= 11):.6f}")
