"""Cycle 247 T3 (PREREG247, I-424): are case 232's 555 serpentine-grid permutations (98 null slots x 6 read-offs x
sigma / sigma^-1) already rows of bank.bin / all.bin (97 x int16 LE per row, row = pt index -> ct index, as plant233.py)?
A row is counted as a match if it equals a case-232 permutation or its inverse.  Descriptive overlap only."""
import numpy as np, hashlib, collections
from null247 import perms
from ser246 import GRID, sigma
P = perms(); inv = lambda s: tuple(int(i) for i in np.argsort(s))
S = {s: None for s in P}
lab = collections.defaultdict(list)
for g in GRID: lab[tuple(sigma(*g))].append(g)
for name in ('bank.bin', 'all.bin'):
    raw = open(name, 'rb').read(); A = np.frombuffer(raw, dtype='<i2').reshape(-1, 97)
    rows = {tuple(int(v) for v in r): i for i, r in enumerate(A)}
    hit = [(s, rows[s]) for s in P if s in rows]; hit_inv = [(s, rows[inv(s)]) for s in P if inv(s) in rows]
    print(f"{name} sha256 {hashlib.sha256(raw).hexdigest()} rows {len(A)} distinct_rows {len(rows)}")
    print(f"  case232 perms {len(P)} found_as_row {len(hit)} found_as_inverse_row {len(hit_inv)} any {len({s for s,_ in hit} | {s for s,_ in hit_inv})}")
    for s, r in (hit + hit_inv)[:40]:
        print("   row", r, "configs(k,R,d)", lab[s][:4], "n_configs", len(lab[s]))
    byR = collections.Counter(g[1] for s in ({s for s,_ in hit} | {s for s,_ in hit_inv}) for g in lab[s])
    print("  configs covered by read-off R:", dict(sorted(byR.items())))
