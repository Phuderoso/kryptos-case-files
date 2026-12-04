#!/usr/bin/env python3
"""CI (reduced) for cycle 256 / case 241: reruns au256.py functions (tool unchanged) on a reduced scope:
gate RT plants 0-5 (seed 209861, same stream as the registered run), K4 T1 + brute force, the first 2,000 replicates of every
R3 stratum (209862 spawn streams; batch 1 of the registered run), and the full R2 drop of seat 64 (209866 null, 12,000).
Prints a text that must match data/cycle256/ci256_ref.txt (ci/cmp_float.py)."""
import os, sys
import numpy as np
R = sys.argv[1]
sys.path.insert(0, os.path.join(R, 'tools', 'cycle256'))
import au256 as A
C = A.C; F = A.F
fam = F.Fam(F.POS, C.PT.astype(np.int16))
ok, rows = A.plants(fam, np.random.default_rng(A.SEEDS['plants']), lambda *a: None)
print(f"RT all 24: {ok}/24; first 6 T1 {[round(r['T1'], 6) for r in rows[:6]]}")
ct0 = F.a2i(F.K4).astype(np.int64); TK = fam.score(ct0[None, :])[0][0]
print(f"K4 T1 {TK:.6f} brute {F.brute(ct0.tolist(), F.POS, C.PT.tolist()):.6f}")
A.setwin('W0'); ss = np.random.SeedSequence(A.SEEDS['r3']).spawn(6)
for j, s in enumerate(A.PRIMARY):
    T = A.score(fam, A.gen_seats(np.random.default_rng(ss[j]), s, 2000))
    print(f"R3 {s} first 2000: n(T1>=K4) {int(np.sum(T >= TK - 1e-9))} max {T.max():.6f} mean {T.mean():.6f}")
ss = np.random.SeedSequence(A.SEEDS['r2']).spawn(6)
NULL = [A.gen_seats(np.random.default_rng(ss[j]), s, A.N2) for j, s in enumerate(A.PRIMARY)]
j = F.POS.index(64); fd = F.Fam(np.delete(np.array(F.POS), j), np.delete(C.PT, j).astype(np.int16))
tk = fd.score(ct0[None, :])[0][0]; ks = [int(np.sum(A.score(fd, X) >= tk - 1e-9)) for X in NULL]
print(f"R2 drop seat 64: T1 {tk:.6f} k S1..S6 {ks} pooled {(1 + sum(ks)) / 12001:.6f}")
