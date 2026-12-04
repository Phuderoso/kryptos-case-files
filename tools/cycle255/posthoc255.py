#!/usr/bin/env python3
"""Cycle 255 POST HOC (not in PREREG255, descriptive only): the load readout for the shuffle null.
Regenerates the registered fresh N1 stream (seed 209859, 5,000 replicates, same batches as fp253.null_dist) and records
h_all(w 2) beside T1, so the load-conditioned p of K4 can be compared with the cipher strata. No new seed."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cn255 as C
F = C.F
fam = F.Fam(F.POS, C.PT.astype(np.int16)); ct0 = F.a2i(F.K4)
TK = fam.score(ct0[None, :])[0][0]; HK = C.hall(ct0[None, :].astype(np.int64))[0]
rng = np.random.default_rng(209859); T = []; H = []
for s in range(0, 5000, F.B):
    b = min(F.B, 5000 - s)
    ct = rng.permuted(np.tile(ct0, (b, 1)), axis=1)
    T.append(fam.score(ct)[0]); H.append(C.hall(ct.astype(np.int64)))
T = np.concatenate(T); H = np.concatenate(H)
sel = H[:, 2] >= HK[2]
print(f"N1 fresh (209859, regenerated): K4 p {(1 + np.sum(T >= TK - 1e-9)) / 5001:.5f}; share h_all(w2) >= {HK[2]}: {sel.mean():.4f} (n {sel.sum()}); "
      f"p | load {np.mean(T[sel] >= TK - 1e-9) if sel.any() else float('nan')}; mean h_all w0..3 {np.round(H.mean(0), 3).tolist()}")
from math import comb
pb = sum(comb(24, k) * (5 / 26) ** k * (21 / 26) ** (24 - k) for k in range(HK[2], 25))
print(f"iid-uniform reference: P(Bin(24, 5/26) >= {HK[2]}) = {pb:.5f}")
