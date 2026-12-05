#!/usr/bin/env python3
"""CI (reduced) for cycle 261 / case 246: reruns pc261.py functions (tool unchanged): gates G1-G3, K4's S4 and S3 in all
10 cells, and cell AZ q 0.2 in full (N0 5,000 = 209896, M 1,000 = 209898 with its key stream, ceiling power and K4's p vs N0).
The other cells' nulls / plants, N1, E, PC and the Viterbi readout: hash only (data/cycle261/SHA256SUMS).
Prints a text that must match data/cycle261/ci261_ref.txt."""
import os, sys, tempfile
import numpy as np
R = sys.argv[1]
sys.path.insert(0, os.path.join(R, 'tools', 'cycle261'))
os.chdir(tempfile.mkdtemp())
import pc261 as N
lib = N.build_lib(); sc = N.S4(lib); N.TRI = N.B.trigram_lm()
br, cf = N.brute_gate(sc); print(f"G1 brute {br:.9f} C {cf:.9f} {'PASS' if abs(br - cf) < 1e-8 else 'FAIL'}")
X = np.random.default_rng(N.SEEDS['smoke'] + 2000).integers(0, 26, (4, 97)); z0 = sc(X, 'AZ', 0.0)
print(f"G2 {z0[0]:.9f} {'PASS' if np.ptp(z0) < 1e-9 else 'FAIL'}")
ok, _ = N.ffbs_gate(sc, np.random.default_rng(N.SEEDS['smoke'] + 3000)); print(f"G3 {'PASS' if ok else 'FAIL'}")
k4 = N.B.a2i(N.B.K4)
for alph in N.AL:
    for q in N.QS:
        print(f"K4 {alph} q {q} S4 {sc(k4[None], alph, q)[0]:.6f} S3 {N.s3(k4[None], alph, q)[0]:.6f}")
r0 = np.random.default_rng(N.SEEDS['N0']); N0 = r0.integers(0, 26, (5000, 97)); N0[:, N.POS] = 0
PTM = sc.sample(np.random.default_rng(N.SEEDS['M']), 1000)
kr = np.random.default_rng([N.SEEDS['M'], 0, 0]); CM = N.encrypt(PTM, kr, 'AZ', 0.2)
n0 = sc(N0, 'AZ', 0.2); m4 = sc(CM, 'AZ', 0.2); t = np.quantile(n0, 0.95); k = sc(k4[None], 'AZ', 0.2)[0]
print(f"AZ q 0.2 thr {t:.6f} power_M {(m4 > t).sum()}/1000 K4 p_N0 {(1 + (n0 >= k).sum()) / 5001:.4f}")
