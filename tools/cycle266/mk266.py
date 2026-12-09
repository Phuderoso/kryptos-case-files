#!/usr/bin/env python3
"""Cycle 266 (case 251): shuffled-K4 nulls and planted controls for the both-arbitrary Gromark (I-527).
Independent string-level encryptor (does not share code with gm266.c).
usage: mk266.py k4.txt carter1.txt bank.bin all.bin  -> nulls266.tsv, plants266.tsv
Seeds: nulls 209943-209948 (one per null), plants 209942. (209941 = smoke shuffle, used before the PREREG.)"""
import random, sys, struct
K4 = open(sys.argv[1]).read().strip(); assert len(K4) == 97
raw = open(sys.argv[2], encoding='utf-8', errors='ignore').read().upper()
ENG = ''.join(ch for ch in raw if 'A' <= ch <= 'Z')[30000:]
def perms(fn, q):
    with open(fn, 'rb') as f:
        f.seek(q * 194); return list(struct.unpack('<97h', f.read(194)))
def keygen(pr, n=97):
    k = list(pr); L = len(pr)
    while len(k) < n: k.append((k[-L] + k[-L + 1]) % 10)
    return k
def enc(pt, x, y, k, S, ix, form):
    """plaintext index i -> carved S[i]; key index g = i (ix 0) or S[i] (ix 1); x[letter] = PA^-1 index, y[letter] = CA^-1 index.
    Vig: y(c) = x(p) + k ; Beau: y(c) = k - x(p)."""
    yinv = {v: ch for ch, v in y.items()}; out = [None] * 97
    for i, ch in enumerate(pt):
        g = S[i] if ix else i; d = k[g]
        v = (x[ch] + d) % 26 if form == 'V' else (d - x[ch]) % 26
        out[S[i]] = yinv[v]
    return ''.join(out)
with open('nulls266.tsv', 'w') as f:
    for j, s in enumerate(range(209943, 209949)):
        l = list(K4); random.Random(s).shuffle(l); f.write(f'NULL{j+1}\t{s}\t{"".join(l)}\n')
R = random.Random(209942); A = [chr(65 + i) for i in range(26)]
rows = []
def plant(pid, L, form, err, setname, q, ix):
    while True:
        o = R.randrange(len(ENG) - 200)
        seg = ENG[o:o + 21] + 'EASTNORTHEAST' + ENG[o + 21:o + 50] + 'BERLINCLOCK' + ENG[o + 50:o + 73]
        if len(seg) == 97: break
    xs = A[:]; R.shuffle(xs); ys = A[:]; R.shuffle(ys)
    x = {ch: i for i, ch in enumerate(xs)}; y = {ch: i for i, ch in enumerate(ys)}
    pr = [R.randrange(10) for _ in range(L)]; k = keygen(pr)
    S = list(range(97)) if setname == '-' else perms(setname, q)
    ct = enc(seg, x, y, k, S, ix, form)
    note = ''
    if err:
        t = R.randrange(24); i = 21 + t if t < 13 else 63 + t - 13; c = S[i]
        new = R.choice([a for a in A if a != ct[c]]); ct = ct[:c] + new + ct[c + 1:]; note = f'err_slot{t}_carved{c}'
    rows.append((pid, setname.split('/')[-1], q, ix, L, ''.join(map(str, pr)), form, note or 'strict', ct, seg))
pid = 0
for L in (6, 7):
    for j in range(8):
        plant(f'P{pid:02d}', L, 'B' if j % 4 == 3 else 'V', False, '-', 0, 0); pid += 1
for L in (6, 7):
    for j in range(2):
        plant(f'P{pid:02d}', L, 'V', True, '-', 0, 0); pid += 1
bank, allb = sys.argv[3], sys.argv[4]
for (fn, ix, L) in ((bank, 0, 2), (bank, 0, 3), (allb, 1, 2), (allb, 1, 3)):
    q = R.randrange(165065); plant(f'P{pid:02d}', L, 'V', False, fn, q, ix); pid += 1
with open('plants266.tsv', 'w') as f:
    for r in rows: f.write('\t'.join(map(str, r)) + '\n')
print(len(rows), 'plants; 6 nulls')
