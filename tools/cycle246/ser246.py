"""Cycle 246 Part A (PREREG246, I-414): S. Best's 14 x 7 serpentine grid with a fold at row 3, as an exact transposition
layer under periodic tableau keys.  usage: ser246.py worked | gatet SEED N | gen SEEDPL SEEDNU OUT | run OUT.json CFG.json
Grid: 7 rows x 14 columns, 98 cells; serpentine write (rows 0,2,4,6 left->right, rows 1,3,5 right->left).  97 letters
fill 98 cells with ONE skipped cell at write position k (k = 0..97; the 'null' slot), skipped again on read-off.
Read-offs R0 row-major, R1 column-major, R2 fold-interleave (row r[c], row 6-r[c], r = 0..2, then row 3), R3 same with the
bottom row half-turned (row 6-r[13-c]), R4 stacked rows 0,6,1,5,2,4,3, R5 = R4 with bottom rows reversed.  Each read-off
gives a permutation sigma (pt index -> ct index); both sigma and sigma^-1 are tested (dir 0/1).
Substitution: periodic key p 1-24, forms V (c = p + k), B (c = k - p), A (variant, c = p - k) with plaintext / ciphertext
alphabets AZ/AZ, KA/KA (V = Quagmire III KRYPTOS, K1/K2 style), AZ/KA (the convention of Best's worked example), KA/AZ; key index = ct position mod p (order 'T': transpose then substitute) or
pt position mod p (order 'S': substitute then transpose).  Exact 24/24 crib test (EASTNORTHEAST 21-33, BERLINCLOCK 63-73)."""
import sys, json, random, itertools
from kryptos_text import K4
AZ = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
KA = "KRYPTOSABCDEFGHIJLMNQUVWXZ"
ALPH = {'AZ': (AZ, AZ), 'KA': (KA, KA), 'AZKA': (AZ, KA), 'KAAZ': (KA, AZ)}  # (plaintext alphabet, ciphertext alphabet)
CRIB = {21 + i: ch for i, ch in enumerate("EASTNORTHEAST")}; CRIB.update({63 + i: ch for i, ch in enumerate("BERLINCLOCK")})
ROWS, COLS = 7, 14

def write_cells(k):
    """serpentine write order of the 98 cells; returns list cell(r,c) for pt index 0..96 (cell at write slot k skipped)"""
    order = []
    for r in range(ROWS):
        cs = range(COLS) if r % 2 == 0 else range(COLS - 1, -1, -1)
        order += [(r, c) for c in cs]
    return [cell for s, cell in enumerate(order) if s != k]

def read_order(R):
    if R == 0: return [(r, c) for r in range(ROWS) for c in range(COLS)]
    if R == 1: return [(r, c) for c in range(COLS) for r in range(ROWS)]
    if R in (2, 3):
        o = []
        for r in range(3):
            for c in range(COLS): o += [(r, c), (6 - r, c if R == 2 else COLS - 1 - c)]
        return o + [(3, c) for c in range(COLS)]
    if R in (4, 5):
        o = []
        for r in (0, 6, 1, 5, 2, 4, 3):
            cs = range(COLS) if (R == 4 or r <= 3) else range(COLS - 1, -1, -1)
            o += [(r, c) for c in cs]
        return o

def sigma(k, R, d):
    w = write_cells(k); filled = set(w)
    ro = [cell for cell in read_order(R) if cell in filled]
    pos = {cell: j for j, cell in enumerate(ro)}
    s = [pos[cell] for cell in w]          # pt index -> ct index
    if d == 1:
        inv = [0] * 97
        for i, j in enumerate(s): inv[j] = i
        s = inv
    return s

def consistent(ct, s, alph, form, p, order):
    P, C = ALPH[alph]; key = {}
    for i, ch in CRIB.items():
        j = s[i]; x, y = P.index(ch), C.index(ct[j])
        v = (y - x) % 26 if form == 'V' else (y + x) % 26 if form == 'B' else (x - y) % 26
        r = (j if order == 'T' else i) % p
        if key.setdefault(r, v) != v: return False
    return True

def encrypt(pt, s, alph, form, key, order):
    P, C = ALPH[alph]; p = len(key); ct = [None] * 97
    for i, ch in enumerate(pt):
        j = s[i]; x = P.index(ch); kk = key[(j if order == 'T' else i) % p]
        y = (x + kk) % 26 if form == 'V' else (kk - x) % 26 if form == 'B' else (x - kk) % 26
        ct[j] = C[y]
    return "".join(ct)

def decrypt(ct, s, alph, form, key, order):
    P, C = ALPH[alph]; p = len(key); pt = []
    for i in range(97):
        j = s[i]; y = C.index(ct[j]); kk = key[(j if order == 'T' else i) % p]
        x = (y - kk) % 26 if form == 'V' else (kk - y) % 26 if form == 'B' else (y + kk) % 26
        pt.append(P[x])
    return "".join(pt)

def implied_key(ct, s, alph, form, p, order):
    P, C = ALPH[alph]; key = [None] * p
    for i, ch in CRIB.items():
        j = s[i]; x, y = P.index(ch), C.index(ct[j])
        key[(j if order == 'T' else i) % p] = (y - x) % 26 if form == 'V' else (y + x) % 26 if form == 'B' else (x - y) % 26
    return key

GRID = [(k, R, d) for k in range(98) for R in range(6) for d in (0, 1)]
SUBS = [(a, f, p, o) for a in ALPH for f in 'VBA' for p in range(1, 25) for o in 'TS']

def scan(ct):
    hits = []; S = {g: sigma(*g) for g in GRID}; seen = {}
    for g in GRID:
        key_s = tuple(S[g])
        if key_s in seen: continue            # identical permutations counted once
        seen[key_s] = g
        for sub in SUBS:
            if consistent(ct, S[g], *sub): hits.append(list(g) + list(sub))
    return hits, len(seen)

def plaintext(rng):
    src = [l.split()[1] for l in open('texts243.txt') if l.split()[0] == 'K123pt'][0]
    off = rng.randrange(len(src) - 80); fill = iter(src[off:off + 80])
    return "".join(CRIB[i] if i in CRIB else next(fill) for i in range(97))

def gen(seed_pl, seed_nu, out):
    rng = random.Random(seed_pl); rows = []
    for i in range(10):
        pt = plaintext(rng); g = rng.choice(GRID); a, f, p, o = rng.choice(SUBS); key = [rng.randrange(26) for _ in range(p)]
        rows.append(dict(label=f"PA{i:02d}", pt=pt, ct=encrypt(pt, sigma(*g), a, f, key, o), g=list(g), sub=[a, f, p, o], key=key))
    rng = random.Random(seed_nu); nulls = []
    for i in range(12):
        l = list(K4); rng.shuffle(l); nulls.append((f"NA{i:02d}", "".join(l)))
    json.dump(dict(plants=rows, nulls=nulls), open(out, 'w'), indent=0)

if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == 'worked':
        # Best's Part 4: T+T, H+H, E+E (A=0), minus 7, then Quagmire III KRYPTOS (keys K, R, Y) -> stated "O B P"
        out = []
        for (a, b), kl in zip([("T", "T"), ("H", "H"), ("E", "E")], "KRY"):
            m = (AZ.index(a) + AZ.index(b)) % 26; m7 = (m - 7) % 26
            q_std = KA[(KA.index(AZ[m7]) + KA.index(kl)) % 26]      # KA tableau, K1/K2 style
            q_mix = KA[(AZ.index(AZ[m7]) + KA.index(kl)) % 26]      # straight plaintext row, KA cipher rows
            out.append((AZ[m], AZ[m7], q_std, q_mix))
        print("worked example:", out, "-> carved starts", K4[:3])
    elif cmd == 'gatet':
        # consistent() vs full decrypt-and-compare with the implied key (unknown key letters = 0) on random configs
        rng = random.Random(int(sys.argv[2])); n = int(sys.argv[3]); bad = pos = 0
        for t in range(n):
            if t % 2: pt = plaintext(rng); g = rng.choice(GRID); sub = rng.choice(SUBS); key = [rng.randrange(26) for _ in range(sub[2])]
            ct = encrypt(pt, sigma(*g), sub[0], sub[1], key, sub[3]) if t % 2 else "".join(rng.sample(K4, 97))
            g = rng.choice(GRID) if not t % 2 else g; sub = rng.choice(SUBS) if not t % 2 else sub; s_ = sigma(*g)
            c1 = consistent(ct, s_, *sub); k = [v if v is not None else 0 for v in implied_key(ct, s_, *sub)]
            d = decrypt(ct, s_, sub[0], sub[1], k, sub[3]); c2 = all(d[i] == ch for i, ch in CRIB.items())
            bad += c1 != c2; pos += c1
        print("gateT-A", n, "positives", pos, "mismatches", bad)
    elif cmd == 'gen': gen(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
    elif cmd == 'run':
        cfg = json.load(open(sys.argv[3])); T = [("K4", K4)] + [tuple(x) for x in cfg['nulls']] + [(r['label'], r['ct']) for r in cfg['plants']]
        res = {}
        for lab, ct in T:
            h, nperm = scan(ct); res[lab] = dict(hits=h, nperm=nperm); print(lab, "distinct perms", nperm, "hits", len(h), flush=True)
        json.dump(res, open(sys.argv[2], 'w'))
