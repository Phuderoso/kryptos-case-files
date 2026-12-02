"""Cycle 248 (PREREG248): plants, nulls, gate T for sc248.c.
usage: gen248.py gen SEEDPL SEEDNU OUT.tsv PLANTS.json | gatet SEED N | cross SEED   (see PREREG248)"""
import sys, json, random, subprocess, numpy as np
from kryptos_text import K4
AZ = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"; KA = "KRYPTOSABCDEFGHIJLMNQUVWXZ"
ALPH = {'AZ': (AZ, AZ), 'KA': (KA, KA), 'AZKA': (AZ, KA), 'KAAZ': (KA, AZ)}
CRIB = {21 + i: ch for i, ch in enumerate("EASTNORTHEAST")}; CRIB.update({63 + i: ch for i, ch in enumerate("BERLINCLOCK")})
SUBS = [('M', 'M', 0, '-')] + [(a, f, p, o) for a in ALPH for f in 'VBA' for o in 'TS' for p in range(1, 25)]
def load(): return np.fromfile('perms248.bin', dtype='<i2').reshape(-1, 97)

def encrypt(pt, s, sub, key):
    a, f, p, o = sub; ct = [None] * 97
    for i, ch in enumerate(pt):
        j = int(s[i])
        if f == 'M': ct[j] = key[AZ.index(ch)]; continue
        P, C = ALPH[a]; x = P.index(ch); kk = key[(j if o == 'T' else i) % p]
        ct[j] = C[(x + kk) % 26 if f == 'V' else (kk - x) % 26 if f == 'B' else (x - kk) % 26]
    return "".join(ct)

def consistent(ct, s, sub):
    """independent reference: derive the implied key from the cribs, decrypt every crib cell, compare"""
    a, f, p, o = sub
    if f == 'M':
        m = {}
        for i, ch in CRIB.items(): m.setdefault(ct[int(s[i])], ch)
        if len(set(m.values())) != len(m): return False
        return all(m[ct[int(s[i])]] == ch for i, ch in CRIB.items())
    P, C = ALPH[a]; key = {}
    for i, ch in sorted(CRIB.items()):
        j = int(s[i]); x, y = P.index(ch), C.index(ct[j]); r = (j if o == 'T' else i) % p
        key.setdefault(r, (y - x) % 26 if f == 'V' else (y + x) % 26 if f == 'B' else (x - y) % 26)
    for i, ch in CRIB.items():
        j = int(s[i]); y = C.index(ct[j]); kk = key[(j if o == 'T' else i) % p]
        if P[(y - kk) % 26 if f == 'V' else (kk - y) % 26 if f == 'B' else (y + kk) % 26] != ch: return False
    return True

def plaintext(rng):
    src = [l.split()[1] for l in open('texts243.txt') if l.split()[0] == 'K123pt'][0]
    off = rng.randrange(len(src) - 80); fill = iter(src[off:off + 80])
    return "".join(CRIB[i] if i in CRIB else next(fill) for i in range(97))

def randkey(rng, sub):
    if sub[1] == 'M': l = list(AZ); rng.shuffle(l); return "".join(l)
    return [rng.randrange(26) for _ in range(sub[2])]

if __name__ == "__main__":
    cmd = sys.argv[1]; P = load()
    if cmd == 'gen':
        rng = random.Random(int(sys.argv[2])); plants = []
        for i in range(20):
            pt = plaintext(rng); q = rng.randrange(len(P)); sub = rng.choice(SUBS); key = randkey(rng, sub)
            plants.append(dict(label=f"PL{i:02d}", pt=pt, ct=encrypt(pt, P[q], sub, key), perm=q, sub=list(sub), key=key))
        rng = random.Random(int(sys.argv[3])); nulls = []
        for i in range(24):
            l = list(K4); rng.shuffle(l); nulls.append((f"NU{i:02d}", "".join(l)))
        assert len({c for _, c in nulls}) == 24
        with open(sys.argv[4], 'w') as f:
            f.write(f"K4\t{K4}\n")
            for lab, c in nulls: f.write(f"{lab}\t{c}\n")
            for r in plants: f.write(f"{r['label']}\t{r['ct']}\n")
        json.dump(plants, open(sys.argv[5], 'w'), indent=0)
    elif cmd == 'gatet':
        # consistent() on true configs of fresh plants (must be True) and on random (perm, sub) of shuffles; write the
        # random-config cases to a file and compare with sc248 restricted to the same perm (C vs Python)
        rng = random.Random(int(sys.argv[2])); n = int(sys.argv[3]); tp = 0; rows = []
        for t in range(n):
            q = rng.randrange(len(P)); sub = rng.choice(SUBS)
            if t % 2:
                pt = plaintext(rng); ct = encrypt(pt, P[q], sub, randkey(rng, sub)); tp += consistent(ct, P[q], sub); rows.append((q, ct))
            else:
                ct = "".join(rng.sample(K4, 97)); rows.append((q, ct))
        print("gateT true-config plants", n // 2, "consistent", tp)
        bad = 0; tested = 0
        for j, (q, ct) in enumerate(rows[:300]):
            P[q:q+1].tofile('gt_perm.bin'); open('gt_text.tsv', 'w').write(f"G{j}\t{ct}\n")
            out = subprocess.run(['./sc248', 'gt_perm.bin', 'gt_text.tsv'], capture_output=True, text=True).stdout.split('\n')
            chit = {tuple(l.split('\t')[3:7]) for l in out if l.startswith('HIT')}
            phit = {(a, f, str(p), o) for (a, f, p, o) in SUBS if consistent(ct, P[q], (a, f, p, o))}
            bad += chit != phit; tested += 1
        print("gateT C-vs-Python full sub scan on", tested, "random (perm, shuffle) pairs: mismatches", bad)
