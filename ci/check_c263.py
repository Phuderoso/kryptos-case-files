#!/usr/bin/env python3
"""CI (reduced) for cycle 263 / case 248: reruns pn263.py functions (tool unchanged) without the support bank:
K4's direct (identity-frame) loads in all 4,992 cells (12 alphabet pairs), the independent brute-force recount of those 4,992
values, the same-alphabet regression of the identity-frame loads against case 245's kernel (pn260.c), and part D in full
(10,000 shuffles, seed 209911). Part A (bank), the plants and part E need perms97.bin (run run263.sh).
Prints a text that must match data/cycle263/ci263_ref.txt."""
import hashlib, os, sys, tempfile
import numpy as np
R = sys.argv[1]
sys.path.insert(0, os.path.join(R, 'tools', 'cycle263')); sys.path.insert(0, os.path.join(R, 'tools', 'cycle260'))
os.chdir(tempfile.mkdtemp())
import pn263 as N
import pn260 as O
I = np.arange(97, dtype=np.int16)
def direct(t): return N.one(t, I, N.PAIRS).reshape(-1)
Dk = direct(N.CT)
print("direct loads sha", hashlib.sha256(Dk.astype(np.int32).tobytes()).hexdigest()[:16], "sum", int(Dk.sum()))
shape = (len(N.PAIRS), 2, 2, 26, 4)
bad = 0
for k in range(Dk.size):
    q, g, o, p, w = np.unravel_index(k, shape)
    bad += N.load_scalar(N.CT, I, N.PAIRS[q], N.SG[g], N.OR[o], p + 1, w) != Dk[k]
print(f"recount {Dk.size - bad}/{Dk.size}")
reg = N.one(N.CT, I, N.REG); nb = 0
for qi, a in enumerate(('AZ', 'KA')): nb += int((reg[qi] != O.one(N.CT, I, a)).sum())
print(f"regression vs pn260 kernel (identity frame, AZ/AZ and KA/KA) differing cells: {nb} of {reg.size}")
rng = np.random.default_rng(N.SEEDS['D_null'])
Dn = np.stack([direct(rng.permutation(N.CT).astype(np.int32)) for _ in range(N.ND)])
pc = (1 + (Dn >= Dk[None, :]).sum(0)) / (N.ND + 1)
srt = np.sort(Dn, 0); pn = np.empty(Dn.shape)
for c in range(Dn.shape[1]): pn[:, c] = (N.ND - np.searchsorted(srt[:, c], Dn[:, c], 'left')) / (N.ND + 1)
k = int(np.argmin(pc)); pfam = (1 + (pn.min(1) <= pc[k]).sum()) / (N.ND + 1)
print(f"D minp {pc[k]:.6f} cell {k} load {int(Dk[k])} family {pfam:.6f} n_lt_05 {int((pc < 0.05).sum())}")
