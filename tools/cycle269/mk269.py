#!/usr/bin/env python3
"""Cycle 269 (case 252): shuffled-K4 nulls, planted controls and the independent recount for the fold-partner key (I-422).
Independent string-level implementation (shares no code with fold269.c): geometry from grid coordinates, encryption on letters.
usage: mk269.py plants K4.txt carter1.txt SEED  -> plants269.tsv   (one line per plant: id seed kind src cph ap ak ac d sh path fold n o ct pt pairs)
       mk269.py nulls  K4.txt SEED0 N            -> nulls269.tsv
       mk269.py configs SEED N                   -> N random configs for the eval recount (stdout)
Plants: S1 forward (non-injective tables allowed: the plant must still pass), S2 only where the decrypt table is bijective (encryptable), S3a/S3b always."""
import random, sys
KA = "KRYPTOSABCDEFGHIJLMNQUVWXZ"; AZ = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ALPH = [AZ, KA]
SHAPES = [(14, 7), (7, 14), (2, 49), (49, 2)]
def route(sh, path):
    R, C = SHAPES[sh]; out = []
    if path <= 2:
        for r in range(R):
            cols = list(range(C))
            if (path == 1 and r % 2 == 1) or (path == 2 and r % 2 == 0): cols.reverse()
            out += [(r, c) for c in cols]
    else:
        for c in range(C):
            rows = list(range(R))
            if (path == 4 and c % 2 == 1) or (path == 5 and c % 2 == 0): rows.reverse()
            out += [(r, c) for r in rows]
    return out
def geometry(sh, path, fold, n, o):
    """returns (pairs [(first,second)], singles) over text indices 0..96"""
    R, C = SHAPES[sh]; rt = route(sh, path); at = {}
    for t, cell in enumerate(rt):
        if t == n: at[cell] = None
        else: at[cell] = t if t < n else t - 1
    cellof = {v: k for k, v in at.items() if v is not None}
    pairs = []; singles = []
    for i in range(97):
        r, c = cellof[i]
        r2 = R - 1 - r if fold in (0, 2) else r; c2 = C - 1 - c if fold in (1, 2) else c
        if (r2, c2) == (r, c): singles.append(i); continue
        j = at[(r2, c2)]
        if j is None: singles.append(i); continue
        first = (i < j) if o == 0 else (r * C + c < r2 * C + c2)
        if first: pairs.append((i, j))
    return pairs, singles
def enc1(cp, ap, ak, d, p, kletter):
    xp = ALPH[ap].index(p); xk = ALPH[ak].index(kletter)
    return (xp + xk + d) % 26 if cp == 0 else ((xk - xp + d) % 26 if cp == 1 else (xp - xk + d) % 26)
def cl(ac, x): return ALPH[ac][x]
S2INV = {}
def decx(cp, xc, xk, d): return (xc - xk - d) % 26 if cp == 0 else ((xk + d - xc) % 26 if cp == 1 else (xc + xk - d) % 26)
def encrypt_pair(src, cp, ap, ak, ac, d, a, b):
    """plaintext letters a (first), b (second) -> cipher letters (cf, cs) or None for S2 non-solvable"""
    if src == 0:
        return cl(ac, enc1(cp, ap, ak, d, a, b)), cl(ac, enc1(cp, ap, ak, d, b, a))
    if src == 2:
        cf = cl(ac, enc1(cp, ap, ak, d, a, b)); cs = cl(ac, enc1(cp, ap, ak, d, b, cf)); return cf, cs
    if src == 3:
        cs = cl(ac, enc1(cp, ap, ak, d, b, a)); cf = cl(ac, enc1(cp, ap, ak, d, a, cs)); return cf, cs
    key = (cp, ap, ak, ac, d)
    if key not in S2INV:
        inv = {}
        for cf in AZ:
            for cs in AZ:  # candidate ciphertext pair -> plaintext pair it decrypts to (key = partner ciphertext)
                pa = ALPH[ap][decx(cp, ALPH[ac].index(cf), ALPH[ak].index(cs), d)]; pb = ALPH[ap][decx(cp, ALPH[ac].index(cs), ALPH[ak].index(cf), d)]
                inv.setdefault((pa, pb), []).append((cf, cs))
        S2INV[key] = inv
    sols = S2INV[key].get((a, b), []); return sols[0] if len(sols) == 1 else None
def bijective(src, cp, ap, ak, ac, d):
    seen = set()
    for a in AZ:
        for b in AZ:
            r = encrypt_pair(src, cp, ap, ak, ac, d, a, b)
            if r is None or r in seen: return False
            seen.add(r)
    return True
def encrypt(pt, cfg, geo):
    src, cp, ap, ak, ac, d = cfg; pairs, singles = geo; ct = [None] * 97
    for f, s in pairs:
        r = encrypt_pair(src, cp, ap, ak, ac, d, pt[f], pt[s]); ct[f], ct[s] = r
    for i in singles: ct[i] = cl(ac, enc1(cp, ap, ak, d, pt[i], ALPH[ak][0]))
    return ''.join(ct)
CRIBS = [(21, 'EASTNORTHEAST'), (63, 'BERLINCLOCK')]
def main():
    m = sys.argv[1]
    if m == 'nulls':
        k4 = open(sys.argv[2]).read().strip(); s0 = int(sys.argv[3]); n = int(sys.argv[4])
        with open('nulls269.tsv', 'w') as f:
            for j in range(n):
                l = list(k4); random.Random(s0 + j).shuffle(l); f.write(f'NULL{j+1}\t{s0+j}\t{"".join(l)}\n')
    elif m == 'configs':
        R = random.Random(int(sys.argv[2]))
        for _ in range(int(sys.argv[3])):
            print(R.randrange(4), R.randrange(3), R.randrange(2), R.randrange(2), R.randrange(2), R.randrange(26), R.randrange(4), R.randrange(6), R.randrange(3), R.randrange(98), R.randrange(2))
    elif m == 'plants':
        k4 = open(sys.argv[2]).read().strip(); raw = open(sys.argv[3], encoding='utf-8', errors='ignore').read().upper()
        ENG = ''.join(ch for ch in raw if 'A' <= ch <= 'Z')[30000:]; seed = int(sys.argv[4]); R = random.Random(seed)
        out = []
        def s2_decrypt_pair(cp, ap, ak, ac, d, cf, cs):
            return (ALPH[ap][decx(cp, ALPH[ac].index(cf), ALPH[ak].index(cs), d)], ALPH[ap][decx(cp, ALPH[ac].index(cs), ALPH[ak].index(cf), d)])
        for pid in range(26):
            src = pid % 4; kind = 'oneerr' if pid >= 20 else 'strict'
            while True:
                cp, ap, ak, ac, d = R.randrange(3), R.randrange(2), R.randrange(2), R.randrange(2), R.randrange(26)
                sh, path, fold, n, o = R.randrange(4), R.randrange(6), R.randrange(3), R.randrange(98), R.randrange(2)
                while True:
                    off = R.randrange(len(ENG) - 200)
                    seg = ENG[off:off + 21] + 'EASTNORTHEAST' + ENG[off + 21:off + 50] + 'BERLINCLOCK' + ENG[off + 50:off + 73]
                    if len(seg) == 97: break
                pt = seg
                if kind == 'oneerr':
                    pos = R.choice(list(range(21, 34)) + list(range(63, 74))); l = list(pt); l[pos] = R.choice([x for x in AZ if x != l[pos]]); pt = ''.join(l)
                geo = geometry(sh, path, fold, n, o)
                if src != 1:
                    ct = encrypt(pt, (src, cp, ap, ak, ac, d), geo); break
                # S2 is not encryptable for arbitrary text: build ciphertext pairs whose decryption equals the (cribbed) target on crib cells
                ctl = [None] * 97; ptl = list(pt); ok = True
                crib = {}
                for st, w in CRIBS:
                    for k, ch in enumerate(w): crib[st + k] = pt[st + k] if kind == 'oneerr' else ch
                for f, sc in geo[0]:
                    cand = [(cf, cs) for cf in AZ for cs in AZ if all(crib.get(x) in (None, y) for x, y in zip((f, sc), s2_decrypt_pair(cp, ap, ak, ac, d, cf, cs)))]
                    if not cand: ok = False; break
                    cf, cs = R.choice(cand); ctl[f], ctl[sc] = cf, cs; ptl[f], ptl[sc] = s2_decrypt_pair(cp, ap, ak, ac, d, cf, cs)
                if not ok: continue
                for i in geo[1]:
                    c = cl(ac, enc1(cp, ap, ak, d, crib[i], ALPH[ak][0])) if i in crib else R.choice(AZ); ctl[i] = c; ptl[i] = ALPH[ap][decx(cp, ALPH[ac].index(c), 0, d)]
                ct = ''.join(ctl); pt = ''.join(ptl); break
            out.append(f'P{pid:02d}\t{seed}\t{kind}\t{src}\t{cp}\t{ap}\t{ak}\t{ac}\t{d}\t{sh}\t{path}\t{fold}\t{n}\t{o}\t{ct}\t{pt}\t' + ','.join(f'{x}:{y}' for x, y in geo[0]))
        open('plants269.tsv', 'w').write('\n'.join(out) + '\n')
main()
