"""Cycle 248 post hoc (declared in case 234): (1) M-layer control, 5 plants with a random simple substitution (seed 209825),
because the 20 registered plants drew no M layer; (2) descriptive overlap of perms248 with bank.bin / all.bin rows."""
import random, subprocess, hashlib, numpy as np
from gen248 import encrypt, plaintext, randkey, load
P = load(); rng = random.Random(209825); rows = []
for i in range(5):
    pt = plaintext(rng); q = rng.randrange(len(P)); sub = ('M', 'M', 0, '-'); ct = encrypt(pt, P[q], sub, randkey(rng, sub)); rows.append((f"PM{i}", q, ct))
open('textsM248.tsv', 'w').write("".join(f"{l}\t{c}\n" for l, _, c in rows))
out = subprocess.run(['./sc248', 'perms248.bin', 'textsM248.tsv'], capture_output=True, text=True).stdout.split('\n')
for l, q, c in rows:
    hm = [int(x.split('\t')[2]) for x in out if x.startswith(f"HIT\t{l}\t") and x.split('\t')[3] == 'M']
    print(l, "true perm", q, "M hits", len(hm), "true recovered", q in hm)
S = {tuple(int(v) for v in r) for r in P}; Inv = {tuple(int(v) for v in np.argsort(r)) for r in P}
for name in ('bank.bin', 'all.bin'):
    raw = open(name, 'rb').read(); A = np.frombuffer(raw, dtype='<i2').reshape(-1, 97); R = {tuple(int(v) for v in r) for r in A}
    print(name, hashlib.sha256(raw).hexdigest()[:16], "rows", len(A), "perms248 in rows", len(S & R), "(inverse-closed list, so inverses same)", len(Inv & R))
