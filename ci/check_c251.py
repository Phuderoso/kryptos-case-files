#!/usr/bin/env python3
"""CI check for cycle 251 (case 236): integrity of the frozen key list without the support banks.
usage: check_c251.py keys251.bin keys251.tsv superset.bin superset.tsv
superset = keys251.py run with NO earlier lists (nothing dropped as a cross-list duplicate). Every frozen window must equal the
superset window with the same (family, variant, offset, conv) label; every window must be 97 values in 0..25; no duplicates;
the tier-B prefix (DE32, DE16, DE8, DEA32, EN32X) must be exactly the first 11,940 windows."""
import sys
N = 97
kb, kt, sb, st = sys.argv[1:5]
def load(b, t):
    B = open(b, 'rb').read(); T = [tuple(l.rstrip('\n').split('\t')) for l in open(t)]
    assert len(B) == N * len(T), (b, len(B), len(T))
    return [B[i * N:(i + 1) * N] for i in range(len(T))], T
K, KT = load(kb, kt); S, STT = load(sb, st)
idx = {lab: w for w, lab in zip(S, STT)}
bad = sum(1 for w, lab in zip(K, KT) if idx.get(lab) != w)
rng = sum(1 for w in K if len(w) != N or max(w) > 25)
dup = len(K) - len(set(K))
TIERB = {'DE32', 'DE16', 'DE8', 'DEA32', 'EN32X'}
nb = sum(1 for lab in KT if lab[0] in TIERB)
pref = all(lab[0] in TIERB for lab in KT[:nb])
print(f"windows {len(K)} label-mismatch {bad} out-of-range {rng} duplicates {dup} tierB {nb} prefix {pref}")
sys.exit(0 if (bad == 0 and rng == 0 and dup == 0 and nb == 11940 and pref and len(K) == 67128) else 1)
