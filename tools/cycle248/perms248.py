"""Cycle 248 (PREREG248, I-430 new family): ORDER-DEFINED grid transpositions -- the cell order of a grid is given by a
magic square (cell value order), a space-filling curve (generalized Hilbert 'gilbert2d', Morton Z-order, Gray-coded Morton),
or a knight's tour (Warnsdorff, fixed tie-break); plus 1-D pruned bit-reversal / Gray-code permutations of 0..96.
Model: plaintext written along the ORDER, ciphertext read along a STANDARD order (row-major, column-major, row-boustrophedon,
column-boustrophedon) -- dir 0 -- or the reverse roles (dir 1).  Grids with N >= 97 cells: occupied cells are the first 97 of the
standard order (occ S) or the first 97 of the ORDER (occ C, e.g. magic values 1..97).  Every perm is pt index -> ct index.
usage: perms248.py build OUT.bin OUT.tsv   (also self-checks: magic sums, curve/tour validity)"""
import sys, itertools, numpy as np
SHAPES = [(7,14),(14,7),(9,11),(11,9),(10,10),(5,20),(20,5),(4,25),(25,4),(8,13),(13,8),(6,17),(17,6),(11,11),(12,12),(3,33),(33,3)]

def sgn(x): return (x > 0) - (x < 0)
def gen2d(x, y, ax, ay, bx, by):
    w = abs(ax + ay); h = abs(bx + by); dax, day, dbx, dby = sgn(ax), sgn(ay), sgn(bx), sgn(by)
    if h == 1:
        for _ in range(w): yield (x, y); x, y = x + dax, y + day
        return
    if w == 1:
        for _ in range(h): yield (x, y); x, y = x + dbx, y + dby
        return
    ax2, ay2, bx2, by2 = ax // 2, ay // 2, bx // 2, by // 2
    w2 = abs(ax2 + ay2); h2 = abs(bx2 + by2)
    if 2 * w > 3 * h:
        if (w2 % 2) and (w > 2): ax2, ay2 = ax2 + dax, ay2 + day
        yield from gen2d(x, y, ax2, ay2, bx, by)
        yield from gen2d(x + ax2, y + ay2, ax - ax2, ay - ay2, bx, by)
    else:
        if (h2 % 2) and (h > 2): bx2, by2 = bx2 + dbx, by2 + dby
        yield from gen2d(x, y, bx2, by2, ax2, ay2)
        yield from gen2d(x + bx2, y + by2, ax, ay, bx - bx2, by - by2)
        yield from gen2d(x + (ax - dax) + (bx2 - dbx), y + (ay - day) + (by2 - dby), -bx2, -by2, -(ax - ax2), -(ay - ay2))

def gilbert(R, C):
    """generalized Hilbert curve on R rows x C cols; returns list of (r, c)"""
    W, H = C, R
    pts = list(gen2d(0, 0, W, 0, 0, H)) if W >= H else list(gen2d(0, 0, 0, H, W, 0))
    return [(y, x) for x, y in pts]

def morton_key(r, c):
    k = 0
    for b in range(6): k |= ((c >> b) & 1) << (2 * b) | ((r >> b) & 1) << (2 * b + 1)
    return k
def gray_inv(g):
    b = 0
    while g: b ^= g; g >>= 1
    return b
def morton(R, C): return sorted(((r, c) for r in range(R) for c in range(C)), key=lambda rc: morton_key(*rc))
def graymorton(R, C): return sorted(((r, c) for r in range(R) for c in range(C)), key=lambda rc: gray_inv(morton_key(*rc)))

def siamese(n):
    M = [[0] * n for _ in range(n)]; r, c = 0, n // 2
    for v in range(1, n * n + 1):
        M[r][c] = v; nr, nc = (r - 1) % n, (c + 1) % n
        if M[nr][nc]: nr, nc = (r + 1) % n, c
        r, c = nr, nc
    return M
def doubly_even(n):
    return [[(n * n + 1 - (n * i + j + 1)) if (i % 4 == j % 4 or (i % 4) + (j % 4) == 3) else n * i + j + 1 for j in range(n)] for i in range(n)]
def strachey(n):
    m = n // 2; k = (n - 2) // 4; A = siamese(m); M = [[0] * n for _ in range(n)]
    for i in range(m):
        for j in range(m):
            M[i][j] = A[i][j]; M[i + m][j + m] = A[i][j] + m * m; M[i][j + m] = A[i][j] + 2 * m * m; M[i + m][j] = A[i][j] + 3 * m * m
    for i in range(m):
        cols = list(range(1, k + 1)) if i == m // 2 else list(range(k))
        for j in cols: M[i][j], M[i + m][j] = M[i + m][j], M[i][j]
        for j in range(n - k + 1, n): M[i][j], M[i + m][j] = M[i + m][j], M[i][j]
    return M
def is_magic(M):
    n = len(M); s = n * (n * n + 1) // 2
    return (sorted(v for row in M for v in row) == list(range(1, n * n + 1)) and all(sum(r) == s for r in M)
            and all(sum(M[i][j] for i in range(n)) == s for j in range(n)) and sum(M[i][i] for i in range(n)) == s
            and sum(M[i][n - 1 - i] for i in range(n)) == s)
def magic_order(M):
    n = len(M); return [rc for _, rc in sorted((M[r][c], (r, c)) for r in range(n) for c in range(n))]
DURER = [[16,3,2,13],[5,10,11,8],[9,6,7,12],[4,15,14,1]]

KN = [(1,2),(2,1),(2,-1),(1,-2),(-1,-2),(-2,-1),(-2,1),(-1,2)]
def warnsdorff(R, C, start, rot):
    moves = KN[rot:] + KN[:rot]; seen = {start}; path = [start]; r, c = start
    def nb(r, c): return [(r + a, c + b) for a, b in moves if 0 <= r + a < R and 0 <= c + b < C and (r + a, c + b) not in seen]
    while len(path) < R * C:
        cand = nb(r, c)
        if not cand: return None
        best = min(cand, key=lambda q: len(nb(*q)))   # stable: first in move order wins ties
        seen.add(best); path.append(best); r, c = best
    return path

def std_orders(R, C):
    return {'row': [(r, c) for r in range(R) for c in range(C)],
            'col': [(r, c) for c in range(C) for r in range(R)],
            'rowb': [(r, c) for r in range(R) for c in (range(C) if r % 2 == 0 else range(C - 1, -1, -1))],
            'colb': [(r, c) for c in range(C) for r in (range(R) if c % 2 == 0 else range(R - 1, -1, -1))]}

def syms(order, R, C):
    out = {'id': order, 'fh': [(r, C - 1 - c) for r, c in order], 'fv': [(R - 1 - r, c) for r, c in order],
           'r180': [(R - 1 - r, C - 1 - c) for r, c in order]}
    if R == C: out.update({'tr': [(c, r) for r, c in order], 'atr': [(C - 1 - c, R - 1 - r) for r, c in order],
                           'r90': [(c, R - 1 - r) for r, c in order], 'r270': [(C - 1 - c, r) for r, c in order]})
    return out

def perms_from_order(order, R, C):
    """yield (label_suffix, perm) for 4 standard orders x occ S/C x dir 0/1"""
    for sname, std in std_orders(R, C).items():
        for occ in 'SC':
            filled = set(std[:97]) if occ == 'S' else set(order[:97])
            wr = [x for x in order if x in filled]; rd = [x for x in std if x in filled]
            pos = {x: j for j, x in enumerate(rd)}; s = [pos[x] for x in wr]
            yield f"{sname}:{occ}:0", s
            inv = [0] * 97
            for i, j in enumerate(s): inv[j] = i
            yield f"{sname}:{occ}:1", inv

def bitrev(x, b): return int(format(x, f'0{b}b')[::-1], 2)
def oned():
    out = {}
    for b in (7, 8):
        seqs = {'bitrev': [bitrev(j, b) for j in range(2 ** b)], 'gray': [j ^ (j >> 1) for j in range(2 ** b)],
                'grayinv': [gray_inv(j) for j in range(2 ** b)], 'bitrevgray': [bitrev(j ^ (j >> 1), b) for j in range(2 ** b)]}
        for nm, sq in seqs.items():
            s = [v for v in sq if v < 97]
            out[f"1d:{nm}{b}:0"] = s
            inv = [0] * 97
            for i, j in enumerate(s): inv[j] = i
            out[f"1d:{nm}{b}:1"] = inv
    return out

def build():
    cfg = []   # (label, perm)
    for nm, s in oned().items(): cfg.append((nm, s))
    for R, C in SHAPES:
        curves = {'hilb': gilbert(R, C), 'mort': morton(R, C), 'gmort': graymorton(R, C)}
        for cn, o in curves.items():
            assert sorted(o) == sorted((r, c) for r in range(R) for c in range(C)), (cn, R, C)
            for sy, oo in syms(o, R, C).items():
                for rev in (0, 1):
                    seq = oo[::-1] if rev else oo
                    for suf, s in perms_from_order(seq, R, C): cfg.append((f"{cn}:{R}x{C}:{sy}:rev{rev}:{suf}", s))
        if R == C:
            mags = {11: {'siam': siamese(11)}, 10: {'strachey': strachey(10)}, 12: {'dbleven': doubly_even(12)}}[R]
            for mn, M in mags.items():
                assert is_magic(M), mn
                for sy, oo in syms(magic_order(M), R, C).items():
                    for rev in (0, 1):
                        seq = oo[::-1] if rev else oo
                        for suf, s in perms_from_order(seq, R, C): cfg.append((f"magic-{mn}:{R}x{C}:{sy}:rev{rev}:{suf}", s))
        ntour = 0
        for st in itertools.product(range(R), range(C)):
            for rot in range(8):
                t = warnsdorff(R, C, st, rot)
                if t is None: continue
                assert all(sorted((abs(a[0]-b[0]), abs(a[1]-b[1]))) == [1, 2] for a, b in zip(t, t[1:]))
                ntour += 1
                for suf, s in perms_from_order(t, R, C): cfg.append((f"knight:{R}x{C}:s{st[0]}.{st[1]}:m{rot}:{suf}", s))
        print(f"shape {R}x{C}: knight tours {ntour}", file=sys.stderr)
    assert is_magic(DURER)   # Durer 4x4 (Melencolia I) is too small for 97; recorded only
    seen = {}; labels = {}
    for lab, s in cfg:
        assert sorted(s) == list(range(97)), lab
        t = tuple(s)
        if t not in seen: seen[t] = len(seen); labels[seen[t]] = [lab]
        else: labels[seen[t]].append(lab)
    return seen, labels, len(cfg)

if __name__ == "__main__":
    seen, labels, ncfg = build()
    P = np.array(list(seen.keys()), dtype='<i2'); P.tofile(sys.argv[2])
    with open(sys.argv[3], 'w') as f:
        for i in range(len(P)): f.write(f"{i}\t{len(labels[i])}\t{' '.join(labels[i][:6])}\n")
    print("configs", ncfg, "distinct perms", len(P), "identity present", tuple(range(97)) in seen)
