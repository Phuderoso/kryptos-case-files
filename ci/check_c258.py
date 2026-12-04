#!/usr/bin/env python3
"""CI (reduced) for cycle 258 / case 243: reruns au258.py functions (tool unchanged; au256.py, cn255.py, fp253.py unchanged)
on a reduced scope: gate RT (24 plants, 209882), G1 (K4 T1 vectorised vs brute force, full set + 24 drops), the NEG-D / NEG-F
bounds, and block 0 of the registered null (SeedSequence([209879, 0]), 6 x 2,500) scored on the full set and on the drop of
seat 64. Prints a text that must match data/cycle258/ci258_ref.txt (ci/cmp_float.py)."""
import os, sys
import numpy as np
R = sys.argv[1]
sys.path.insert(0, os.path.join(R, 'tools', 'cycle258'))
import au258 as B
A = B.A; C = B.C; F = B.F
ok, rows = A.plants(B.fam_for(None), np.random.default_rng(B.SEEDS['plants']), lambda *a: None)
print(f"RT {ok}/24; first 6 T1 {[round(r['T1'], 6) for r in rows[:6]]}")
print(f"bounds NEG-D {B.NEG_D_MAX} NEG-F {B.NEG_F_MAX}")
ct0 = F.a2i(F.K4).astype(np.int64); g = 0
for j in [None] + list(range(24)):
    fd = B.fam_for(j); tk = float(fd.score(ct0[None, :])[0][0]); g += abs(tk - F.brute(ct0.tolist(), list(fd.pos), list(fd.pt.tolist()))) < 1e-9
print(f"G1 {g}/25")
A.setwin('W0'); ss = np.random.SeedSequence([B.SEEDS['null'], 0]).spawn(6)
NULL = [A.gen_seats(np.random.default_rng(ss[s]), st, B.NB) for s, st in enumerate(B.PRIMARY)]
for j in [None, F.POS.index(64)]:
    fd = B.fam_for(j); tk = float(fd.score(ct0[None, :])[0][0]); ks = [int(np.sum(A.score(fd, X) >= tk - 1e-9)) for X in NULL]
    print(f"block 0 {'full' if j is None else 'drop 64'}: T1 {tk:.6f} k S1..S6 {ks} pooled {(1 + sum(ks)) / (1 + 6 * B.NB):.5f}")
