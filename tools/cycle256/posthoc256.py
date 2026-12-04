#!/usr/bin/env python3
"""Cycle 256 POST HOC (not in PREREG256, descriptive only): the NEG gate read per draw.
Regenerates the registered R2 null (209866) and NEG draws (209868) exactly as au256.py does (no new seed) and prints, per draw,
how many of the 24 drops give pooled p <= 0.05, because the 24 drops of one draw are strongly correlated (effective n ~ 120)."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import au256 as A
C = A.C; F = A.F
A.setwin('W0'); ss = np.random.SeedSequence(A.SEEDS['r2']).spawn(6)
NULL = [A.gen_seats(np.random.default_rng(ss[j]), s, A.N2) for j, s in enumerate(A.PRIMARY)]
ns = np.random.SeedSequence(A.SEEDS['neg']).spawn(6)
NEG = np.concatenate([A.gen_seats(np.random.default_rng(ns[j]), s, A.NNEG) for j, s in enumerate(A.PRIMARY)])
M = np.zeros((len(NEG), 24))
for j in range(24):
    fd = F.Fam(np.delete(np.array(F.POS), j), np.delete(C.PT, j).astype(np.int16))
    allT = np.sort(np.concatenate([A.score(fd, X) for X in NULL])); tn = fd.score(NEG)[0]
    M[:, j] = (1 + (len(allT) - np.searchsorted(allT, tn - 1e-9))) / (len(allT) + 1)
c = (M <= 0.05).sum(1)
print(f"NEG post hoc: share of pairs {np.mean(M <= 0.05):.4f}; draws with >= 1 drop p <= 0.05: {int(np.sum(c >= 1))}/120; "
      f"draws with >= 12 drops: {int(np.sum(c >= 12))}/120; draws with all 24: {int(np.sum(c == 24))}/120; histogram of counts {np.bincount(c, minlength=25).tolist()}")
from math import comb
print("binomial(120, 0.05) P(X >= 10) = %.4f" % sum(comb(120, k) * .05 ** k * .95 ** (120 - k) for k in range(10, 121)))
