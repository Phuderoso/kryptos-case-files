#!/usr/bin/env python3
"""CI (reduced) for cycle 255 / case 240: reruns cn255.py functions (tool unchanged) on a reduced scope:
gate RT plants 0-5 (seed 209856, same stream as the registered run), K4 T1 + brute force + load, and the first 2,000 replicates
of every stratum S1-S9 and of gate M (209857 spawn streams; batch 1 of the registered runs). Prints a text that must match
data/cycle255/ci255_ref.txt (ci/cmp_float.py). Also checks data/cycle255/support/alpha.bin.gz against the case 239 sha."""
import gzip, hashlib, os, sys
import numpy as np
R = sys.argv[1]
sys.path.insert(0, os.path.join(R, 'tools', 'cycle255'))
import cn255 as C
F = C.F
fam = F.Fam(F.POS, C.PT.astype(np.int16))
ok, rows = C.plants(fam, np.random.default_rng(C.SEEDS['plants']), 6, print)
print(f"RT first 6: {ok}/6")
ct0 = F.a2i(F.K4).astype(np.int64); TK = fam.score(ct0[None, :])[0][0]
print(f"K4 T1 {TK:.6f} brute {F.brute(ct0.tolist(), F.POS, C.PT.tolist()):.6f} load {C.hall(ct0[None, :])[0].tolist()}")
ss = np.random.SeedSequence(C.SEEDS['strata']).spawn(10)
for j, s in enumerate(C.PRIMARY + C.SECONDARY + ['M']):
    T, H = C.sample(fam, np.random.default_rng(ss[j]), s, 2000)
    print(f"{s} first 2000: n(T1>=K4) {int(np.sum(T >= TK - 1e-9))} max {T.max():.6f} mean {T.mean():.6f} n(load2>=11) {int(np.sum(H[:, 2] >= 11))}")
a = hashlib.sha256(gzip.open(os.path.join(R, 'data', 'cycle255', 'support', 'alpha.bin.gz')).read()).hexdigest()
print(f"alpha.bin sha256 {a} {'OK' if a == '2b4ffb693ddd62965ba0e30ccf165f63cdc3916c950d8a28370c0ec05113c84b' else 'MISMATCH'}")
