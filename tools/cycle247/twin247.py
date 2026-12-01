"""Cycle 247 T5 (PREREG247, I-412): reflection twins in Z26.  With the house forms (x = index of the pt letter in X,
V: y = x + k, B: y = k - x, A: y = x - k, ct = Y[y]) and R = reversed alphabet (R[i] = Y[25 - i]):
  (V, X, Y^R, k) = (B, X, Y, 25 - k)   (B, X, Y^R, k) = (V, X, Y, 25 - k)   (A, X, Y^R, k) = (B, X, Y, k - 1)
  (V, X^R, Y, k) = (B, X, Y, k - 1)    (B, X^R, Y, k) = (V, X, Y, k + 1)    (A, X^R, Y, k) = (B, X, Y, 25 - k)
  (V, X^R, Y^R, k) = (A, X, Y, k)
checked on 10,000 random (X, Y, key, pt) per identity (seed 209820); then the census of alpha.bin alphabets whose
reverse is also listed.  Consequence: with a free (crib-implied) key, reversed-alphabet configurations are exact
duplicates of another form; with a fixed key list they are duplicates only if the list holds the mapped window."""
import random, hashlib
rng = random.Random(209820)
def enc(pt, X, Y, f, key):
    out = []
    for i, p in enumerate(pt):
        x = X.index(p); k = key[i]
        y = (x + k) % 26 if f == 'V' else (k - x) % 26 if f == 'B' else (x - k) % 26
        out.append(Y[y])
    return out
ID = [  # (form, revX, revY, key map) -> (form', key map')
 ('V', 0, 1, 'B', lambda k: 25 - k), ('B', 0, 1, 'V', lambda k: 25 - k), ('A', 0, 1, 'B', lambda k: k - 1),
 ('V', 1, 0, 'B', lambda k: k - 1), ('B', 1, 0, 'V', lambda k: k + 1), ('A', 1, 0, 'B', lambda k: 25 - k),
 ('V', 1, 1, 'A', lambda k: k)]
tot = 0
for f, rx, ry, f2, km in ID:
    bad = 0
    for t in range(10000):
        X = list(range(26)); Y = list(range(26)); rng.shuffle(X); rng.shuffle(Y)
        key = [rng.randrange(26) for _ in range(97)]; pt = [rng.randrange(26) for _ in range(97)]
        a = enc(pt, X[::-1] if rx else X, Y[::-1] if ry else Y, f, key)
        b = enc(pt, X, Y, f2, [km(k) % 26 for k in key])
        bad += a != b
    tot += bad
    print(f"({f}, {'X^R' if rx else 'X'}, {'Y^R' if ry else 'Y'}, k) == ({f2}, X, Y, k') : mismatches {bad} / 10000")
print("total mismatches", tot)
d = open('alpha.bin', 'rb').read(); A = [d[i:i + 26] for i in range(0, len(d), 26)]; S = set(A)
rev = sum(a[::-1] in S for a in A); pal = sum(a[::-1] == a for a in A)
print(f"alpha.bin sha256 {hashlib.sha256(d).hexdigest()} alphabets {len(A)} distinct {len(S)} reverse_listed {rev} self_reverse {pal} reverse_pairs {rev // 2}")
