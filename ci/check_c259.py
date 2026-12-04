#!/usr/bin/env python3
"""CI (reduced) for cycle 259 / case 244: reruns au259.py functions (tool unchanged; ld257.py, cn255.py, fp253.py unchanged)
on a reduced scope: gate RC (case 242 B's N1 stream 209873, K4's ten p_N1), gate RT (6 cipher texts), K4's A1 cell z against
the first 400 shuffles of the registered reference (209885), part B (I-481 retro-check, 209890) and the K104 readout.
Prints a text that must match data/cycle259/ci259_ref.txt (ci/cmp_float.py). A1 calibration, power, A2, A3 are not rerun."""
import os, sys
import numpy as np
R = sys.argv[1]
sys.path.insert(0, os.path.join(R, 'tools', 'cycle259'))
import au259 as A
L = A.L
A.P = lambda *a: print(' '.join(str(x) for x in a))
sc = A.Scorer(); ct4 = L.a2i(L.K4)
rng1 = np.random.default_rng(L.SEEDS['B_N1']); N1 = np.tile(ct4, (L.NB1, 1))
for r in range(L.NB1): N1[r, A.NONCRIB] = ct4[A.NONCRIB][rng1.permutation(len(A.NONCRIB))]
s4 = sc.S(ct4); p1 = A.pvec(s4, sc.S(N1))[0]
print("RC p_N1 " + ' '.join(f"{v:.6f}" for v in p1))
print(f"RT {A.gate_rt(np.random.default_rng(A.SEEDS['smoke']))}/6")
Rf = A.shuffles(ct4, np.random.default_rng(A.SEEDS['A1_ref']), 400)
print("A1 z (first 400 refs) " + ' '.join(f"{v:.6f}" for v in A.zvec(s4, sc.S(Rf))[0]))
A.partB(ct4)
