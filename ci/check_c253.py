#!/usr/bin/env python3
"""CI (reduced) for cycle 253 / case 238: reruns fp253.py functions (tool unchanged) on a reduced scope:
G0 offsets and recount, K4 T1 / T2 / F0, G1 brute force, the first 2,000 replicates of N1 (209845) and N2 (209846)
(batch 1 of the registered runs: same generator stream), and plant 0 of gate P (209844). Prints a text that must match
data/cycle253/ci253_ref.txt (ci/cmp_float.py)."""
import os, sys
import numpy as np
R = sys.argv[1]
sys.path.insert(0, os.path.join(R, 'tools', 'cycle253'))
import fp253 as F
pt = F.a2i(F.CRIB); ct0 = F.a2i(F.K4); fam = F.Fam(F.POS, pt)
d = (ct0[F.POS] - pt) % 26; d = np.where(d >= 13, d - 26, d)
print("offsets:", ' '.join(f"{F.CRIB[i]}{F.POS[i]}:{int(d[i]):+d}" for i in range(24)))
T1, T2, h0, best = fam.score(ct0[None, :], detail=True)
print(f"K4 T1 {T1[0]:.6f} T2 {T2[0]:.6f} F0h {h0[0]} best w {best[0]} set {fam.mask_letters(best[1])} n {best[2]} h {best[3]}")
print(f"G1 brute {F.brute(ct0.tolist(), F.POS, pt.tolist()):.6f}")
for nm, seed in (('N1', 209845), ('N2', 209846)):
    D = F.null_dist(fam, np.random.default_rng(seed), 2000, nm, ct0)
    print(f"{nm} first 2000: n(T1>=K4) {int(np.sum(D[:, 0] >= T1[0] - 1e-12))} max {D[:, 0].max():.6f} mean {D[:, 0].mean():.6f} "
          f"n(T2>=K4) {int(np.sum(D[:, 1] >= T2[0] - 1e-12))} n(h0>=9) {int(np.sum(D[:, 2] >= 9))}")
ct, Ls = F.plant(np.random.default_rng(209844), fam, ct0, 0.9)
print(f"plant 0 set {Ls} T1 {fam.score(ct[None, :])[0][0]:.6f}")
