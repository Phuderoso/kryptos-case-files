"""Cycle 245 (PREREG245): Trifid with separate fractionation (A, crib side) and recombination (B, carved side) cubes.
Part S: two arbitrary cubes (exact SAT, CaDiCaL via pysat), p 1-97, o0/o1.  Part R: one cube, output triple read in axis
order pi (5 non-identity pi; pi = id is case 20).  Encoding of the Trifid stream as tools/k4_trifid_sat.py (case 20).
o0: carved = Trifid(pt; in A, out B).  o1: pt = Trifid(carved; in B, out A).
usage: tri245.py gen | sat OUT.json [labels...] | gatet | decode"""
import sys, json, random, itertools, time
import numpy as np
from multiprocessing import Pool
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from kryptos_text import K4
SYM = "ABCDEFGHIJKLMNOPQRSTUVWXYZ#"
TRI = [(a, b, c) for a in range(3) for b in range(3) for c in range(3)]
CRIB = {21 + i: ch for i, ch in enumerate("EASTNORTHEAST")}; CRIB.update({63 + i: ch for i, ch in enumerate("BERLINCLOCK")})
PIS = [pi for pi in itertools.permutations(range(3)) if pi != (0, 1, 2)]
ID = (0, 1, 2)

def trifid(x, cin, cout, p, pi=ID):
    """cin, cout: dict symbol -> (l, r, c). Output triple d -> symbol y with coords y[pi[q]] = d[q]."""
    inv = {v: k for k, v in cout.items()}; out = []
    for b in range(0, len(x), p):
        blk = x[b:b + p]; L = len(blk); st = [cin[ch][a] for a in range(3) for ch in blk]
        for k in range(L):
            d = st[3 * k:3 * k + 3]; y = [0, 0, 0]
            for q in range(3): y[pi[q]] = d[q]
            out.append(inv[tuple(y)])
    return "".join(out)

def inv_trifid(y, cin, cout, p, pi=ID):
    inv = {v: k for k, v in cin.items()}; out = []
    for b in range(0, len(y), p):
        blk = y[b:b + p]; L = len(blk); st = []
        for ch in blk: st += [cout[ch][pi[q]] for q in range(3)]
        out += [inv[(st[i], st[L + i], st[2 * L + i])] for i in range(L)]
    return "".join(out)

def cube_from(order):  # order: 27 symbols, cell t = index
    return {s: TRI[t] for t, s in enumerate(order)}

def eqs(ct, p, o, pi=None):
    """Equalities ((cube, sym, digit), (cube, sym, digit)). pi None -> two cubes A/B; else single cube A with pi."""
    n = len(ct); eq = []
    two = pi is None; pp = ID if two else pi; cb = 'B' if two else 'A'
    for b in range(0, n, p):
        L = min(p, n - b)
        for k in range(L):
            for q in range(3):
                j = 3 * k + q; ax, i = j // L, j % L
                if o == 0:
                    if b + i in CRIB: eq.append(((cb, ct[b + k], pp[q]), ('A', CRIB[b + i], ax)))
                else:
                    if b + k in CRIB: eq.append((('A', CRIB[b + k], pp[q]), (cb, ct[b + i], ax)))
    return eq

def solve(eq, model=False):
    vid = [0]
    def nv(): vid[0] += 1; return vid[0]
    cubes = sorted({x[0] for e in eq for x in e}) or ['A']
    X = {c: [[nv() for t in range(27)] for s in range(27)] for c in cubes}
    cl = []
    for c in cubes:
        rows = [[X[c][s][t] for t in range(27)] for s in range(27)] + [[X[c][s][t] for s in range(27)] for t in range(27)]
        for lits in rows:
            e = CardEnc.equals(lits, 1, top_id=vid[0], encoding=EncType.seqcounter).clauses; cl += e
            vid[0] = max([vid[0]] + [abs(l) for cc in e for l in cc])
    D = {}
    def dig(c, s, a, v):
        k = (c, s, a, v)
        if k not in D:
            d = nv(); D[k] = d; ts = [X[c][SYM.index(s)][t] for t in range(27) if TRI[t][a] == v]
            cl.append([-d] + ts); [cl.append([d, -x]) for x in ts]
        return D[k]
    for x, y in eq:
        for v in range(3):
            a = dig(*x, v); b = dig(*y, v); cl.append([-a, b]); cl.append([a, -b])
    with Cadical153(bootstrap_with=cl) as S:
        ok = S.solve()
        if not (ok and model): return ok, None
        m = set(l for l in S.get_model() if l > 0)
        cub = {}
        for c in cubes:
            order = [None] * 27
            for s in range(27):
                for t in range(27):
                    if X[c][s][t] in m: order[t] = SYM[s]
            cub[c] = order
        return ok, cub

def scan_text(args):
    label, ct = args; t0 = time.time()
    S = {o: [p for p in range(1, 98) if solve(eqs(ct, p, o))[0]] for o in (0, 1)}
    R = {"".join(map(str, pi)): {o: [p for p in range(1, 98) if solve(eqs(ct, p, o, pi))[0]] for o in (0, 1)} for pi in PIS}
    return label, {"S": S, "R": R, "sec": round(time.time() - t0, 1)}

def plaintext(rng):
    src = [l.split()[1] for l in open('texts243.txt') if l.split()[0] == 'K123pt'][0]
    off = rng.randrange(len(src) - 80); fill = iter(src[off:off + 80])
    return "".join(CRIB[i] if i in CRIB else next(fill) for i in range(97))

def rand_cube(rng):
    o = list(SYM); rng.shuffle(o); return o

def kw_cube(alpha_row, place):
    s = "".join(chr(65 + v) for v in alpha_row)
    return list(s + "#") if place == 'E' else list("#" + s)

def make(pt, A, B, p, o, pi=ID):
    cA, cB = cube_from(A), cube_from(B)
    return trifid(pt, cA, cB, p, pi) if o == 0 else inv_trifid(pt, cB, cA, p, pi)

def decode(ct, A, B, p, o, pi=ID):
    cA, cB = cube_from(A), cube_from(B)
    return inv_trifid(ct, cA, cB, p, pi) if o == 0 else trifid(ct, cB, cA, p, pi)

def lists():
    return {'alpha': np.fromfile('alpha.bin', dtype=np.uint8).reshape(-1, 26),
            'themed': np.fromfile('themed144.bin', dtype=np.uint8).reshape(-1, 26),
            'azka': np.fromfile('azka.bin', dtype=np.uint8).reshape(-1, 26)}
SCOPES = {'K1': ('themed', 'themed'), 'K2a': ('alpha', 'themed'), 'K2b': ('themed', 'alpha'), 'K3a': ('alpha', 'azka'), 'K3b': ('azka', 'alpha')}

def gen():
    rng = random.Random(209807); L = lists(); rows = []
    for i in range(10):  # Part S plants
        while True:
            pt = plaintext(rng); A, B = rand_cube(rng), rand_cube(rng); p = rng.randint(1, 97); o = rng.randint(0, 1)
            ct = make(pt, A, B, p, o)
            if '#' not in ct: break
        rows.append(dict(label=f"PS{i:02d}", part='S', pt=pt, ct=ct, A="".join(A), B="".join(B), p=p, o=o, pi="012"))
    for i in range(10):  # Part R plants, 2 per pi
        pi = PIS[i // 2]
        while True:
            pt = plaintext(rng); A = rand_cube(rng); p = rng.randint(1, 97); o = rng.randint(0, 1)
            ct = make(pt, A, A, p, o, pi)
            if '#' not in ct: break
        rows.append(dict(label=f"PR{i:02d}", part='R', pt=pt, ct=ct, A="".join(A), B="".join(A), p=p, o=o, pi="".join(map(str, pi))))
    for i in range(10):  # Part K plants, 2 per scope
        sc = list(SCOPES)[i // 2]; la, lb = SCOPES[sc]
        while True:
            pt = plaintext(rng); ia = rng.randrange(len(L[la])); ib = rng.randrange(len(L[lb]))
            pa, pb = rng.choice('EF'), rng.choice('EF'); p = rng.randint(1, 97); o = rng.randint(0, 1)
            A, B = kw_cube(L[la][ia], pa), kw_cube(L[lb][ib], pb); ct = make(pt, A, B, p, o)
            if '#' not in ct: break
        rows.append(dict(label=f"PK{i:02d}", part='K', scope=sc, ia=ia, ib=ib, pa=pa, pb=pb, pt=pt, ct=ct, A="".join(A), B="".join(B), p=p, o=o, pi="012"))
    json.dump(rows, open('plants245.json', 'w'), indent=0)
    rng = random.Random(209808); nulls = []
    for i in range(24):
        l = list(K4); rng.shuffle(l); nulls.append(("N%02d" % i, "".join(l)))
    with open('nulls245.tsv', 'w') as f:
        for lab, s in nulls: f.write(f"{lab}\t{s}\n")
    print("plants", len(rows), "nulls", len(nulls))

def texts():
    T = [("K4", K4)] + [tuple(l.split()) for l in open('nulls245.tsv')]
    T += [(r['label'], r['ct']) for r in json.load(open('plants245.json'))]
    return T

if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == 'gen': gen()
    elif cmd == 'sat':
        T = texts(); want = set(sys.argv[3:])
        if want: T = [t for t in T if t[0] in want]
        with Pool(8) as P: res = dict(P.imap_unordered(scan_text, T))
        json.dump(res, open(sys.argv[2], 'w'), indent=0); print("done", len(res))
