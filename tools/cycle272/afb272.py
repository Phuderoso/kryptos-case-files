#!/usr/bin/env python3
"""Cycle 272 (case 254, PREREG272, I-508): ALPHABET-FREE bound for the periodic-key + near-identity model PNI2 on the 24 crib seats.
Relaxation (afb272.c): any two permutations Pi, Ci of Z26 (arbitrary mixed alphabets, either sign); per key class the seats (c, pt)
must have Ci[c] -/+ Pi[pt] in a window of 2w+1 residues; injectivity gives every cipher letter and every plain letter at most b = 2w+1
distinct partners among the fitting seats -> relaxed load = sum over classes of the max-weight b-matching of the seat graph.
Relaxed load >= true load for every alphabet pair, sign and key.  K4's relaxed maximum M over frames excludes e <= 23 - M exceptions.
Modes (K4 only with the explicit flag, I-545):
  test   planted controls + independent recount (scipy MILP) + dominance over case-248 keyword alphabets; no K4
  smoke  the registered run path on a random text
  run --k4   registered run
"""
import ctypes, hashlib, json, os, sys, time, importlib.util
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
K4 = "OBKRUOXOGHULBSOLIFBBWFLRVQQPRNGKSSOTWTQSJQSSEKZZWATJKLUDIAWINFBNYPVTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR"
POS = list(range(21, 34)) + list(range(63, 74)); CRIB = "EASTNORTHEAST" + "BERLINCLOCK"
BANK = os.environ.get("BANK272", os.path.expanduser("~/kryptos_support_backup/perms97.bin"))
BANK_SHA = "004ffc248d17e1a3fbb918122d580c4a0b2461ab4f4d43f3efbdc2e006e7e862"
SEEDS = dict(plants=209981, D_null=209982, A_null=209983, subset=209984, smoke=209985, dom=209986)   # dom uses 209986 (declared in PREREG272 as extra)
NA = int(os.environ.get('NA272', 20)); NSUB = 330131   # NSUB = all frames (the scan is fast enough: ~6 s per text)
ND = int(os.environ.get('ND272', 10000)); NPL = 2000
LIB = None; LOG = None
def P(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True)
    if LOG: LOG.write(s + '\n'); LOG.flush()
def lib():
    global LIB
    if LIB is None:
        so = os.path.join(os.getcwd(), 'afb272.so')
        assert os.system(f"gcc -O2 -march=native -fopenmp -shared -fPIC -o {so} {os.path.join(HERE, 'afb272.c')}") == 0
        LIB = ctypes.CDLL(so)
    return LIB
def ptr(a, t): return a.ctypes.data_as(ctypes.POINTER(t))
def a2i(s): return np.array([ord(c) - 65 for c in s], np.int32)
PT = a2i(CRIB); CT = a2i(K4)
def cellname(k):
    o, r = divmod(k, 104); p, w = divmod(r, 4); return ('PT', 'carved')[o], p + 1, w
def one(ct, S):
    out = np.zeros(208, np.int32)
    lib().one(ptr(np.ascontiguousarray(ct, np.int32), ctypes.c_int), ptr(np.ascontiguousarray(S, np.int16), ctypes.c_int16), ptr(PT, ctypes.c_int), ptr(out, ctypes.c_int))
    return out
def scan(cts, F):
    cts = np.ascontiguousarray(np.atleast_2d(cts), np.int32); nT = len(cts)
    mx = np.zeros((nT, 208), np.int32); arg = np.zeros((nT, 208), np.int64); nat = np.zeros((nT, 208), np.int64)
    lib().scan(ptr(cts, ctypes.c_int), ctypes.c_long(nT), ptr(F, ctypes.c_int16), ctypes.c_long(len(F)), ptr(PT, ctypes.c_int), ptr(mx, ctypes.c_int), ptr(arg, ctypes.c_long), ptr(nat, ctypes.c_long))
    return mx, arg, nat
def load_frames():
    raw = open(BANK, 'rb').read(); assert hashlib.sha256(raw).hexdigest() == BANK_SHA, 'bank sha mismatch'
    B = np.frombuffer(raw, np.int16).reshape(-1, 97); Binv = np.argsort(B, axis=1).astype(np.int16)
    return np.ascontiguousarray(np.concatenate([np.arange(97, dtype=np.int16)[None, :], B, Binv]))

# ---------- independent recount: scipy MILP on distinct pairs (different algorithm, no shared code) ----------
def milp_load(ct, S, pt=PT):
    from scipy.optimize import milp, LinearConstraint, Bounds
    out = np.zeros(208, np.int32)
    for k in range(208):
        o, p, w = cellname(k); b = 2 * w + 1; classes = {}
        for j, i in enumerate(POS):
            s = int(S[i]); classes.setdefault((i if o == 'PT' else s) % p, []).append((int(ct[s]), int(pt[j])))
        tot = 0
        for seats in classes.values():
            pairs = {}
            for cp in seats: pairs[cp] = pairs.get(cp, 0) + 1
            L = list(pairs); n = len(L)
            A = []; 
            for letter, side in [(x, 0) for x in {c for c, _ in L}] + [(x, 1) for x in {q for _, q in L}]:
                A.append([1 if L[i][side] == letter else 0 for i in range(n)])
            res = milp(c=-np.array([pairs[x] for x in L], float), constraints=LinearConstraint(np.array(A), -np.inf, b), integrality=np.ones(n), bounds=Bounds(0, 1))
            tot += int(round(-res.fun))
        out[k] = tot
    return out
def true_load(ct, S, Pi, Ci, sign, order, p, w, pt=PT):
    """window load of a concrete (Pi, Ci) pair, scalar"""
    classes = {}
    for j, i in enumerate(POS):
        s = int(S[i]); d = (Ci[ct[s]] - Pi[pt[j]]) % 26 if sign == 'V' else (Ci[ct[s]] + Pi[pt[j]]) % 26
        classes.setdefault((i if order == 'PT' else s) % p, []).append(d)
    return sum(max(sum(1 for d in ds if min((d - k) % 26, (k - d) % 26) <= w) for k in range(26)) for ds in classes.values())
def cellindex(order, p, w): return ((0 if order == 'PT' else 1) * 26 + p - 1) * 4 + w
def p248():
    spec = importlib.util.spec_from_file_location('pn263', os.path.join(HERE, '..', 'cycle263', 'pn263.py')); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def tests(fast=False):
    """planted controls, independent recount, dominance. Returns dict of gate results; K4 is never read."""
    res = {}; rng = np.random.default_rng(SEEDS['plants']); ident = np.arange(97, dtype=np.int16)
    # (1) independent recount: random texts and random permutation frames, all 208 cells
    nr = 6 if fast else 40; okr = 0
    try: import scipy.optimize  # noqa: F401
    except ImportError:          # CI image has numpy but not scipy: the recount is skipped (reported 0/0), the full run's 40/40 is committed
        nr = 0; P("GATE recount SKIPPED (scipy not installed): 0/0")
    for t in range(nr):
        ct = rng.integers(0, 26, 97).astype(np.int32); S = (ident if t == 0 else rng.permutation(97).astype(np.int16))
        okr += int(np.array_equal(one(ct, S), milp_load(ct, S)))
    res['recount'] = (okr, nr)
    if nr: P(f"GATE recount (scipy MILP vs C, 208 cells each): {okr}/{nr}")
    # (2) planted: arbitrary random permutations, either sign, either order, e exceptions; relaxed load >= 24 - e must hold in the true cell
    okp = 0; tight = 0; npl = 200 if fast else NPL
    for t in range(npl):
        Pi = rng.permutation(26); Ci = rng.permutation(26); sign = 'V' if rng.random() < .5 else 'B'; order = 'PT' if rng.random() < .5 else 'carved'
        p = int(rng.integers(1, 27)); w = int(rng.integers(0, 4)); e = int(rng.integers(0, 4)); S = ident if t % 4 == 0 else rng.permutation(97).astype(np.int16)
        K = rng.integers(0, 26, p); inv = np.argsort(Ci); ct = np.zeros(97, np.int32); ept = rng.choice(24, e, replace=False) if e else []
        pt = rng.integers(0, 26, 97).astype(np.int32); pt[POS] = PT
        for i in range(97):
            s = int(S[i]); k = K[(i if order == 'PT' else s) % p]; n = int(rng.integers(-w, w + 1))
            if i in POS and POS.index(i) in ept: n = int(rng.choice([v for v in range(26) if min(v, 26 - v) > w]))
            v = (Pi[pt[i]] + k + n) % 26 if sign == 'V' else (k + n - Pi[pt[i]]) % 26
            ct[s] = inv[v]
        tl = true_load(ct, S, Pi, Ci, sign, order, p, w); rl = int(one(ct, S)[cellindex(order, p, w)])
        okp += int(tl >= 24 - e and rl >= tl); tight += int(rl == tl)
    res['plants'] = (okp, npl, tight); P(f"GATE plants (random permutation alphabets): {okp}/{npl} relaxed >= true >= 24-e; relaxed == true in {tight}")
    # (3) dominance over the case-248 keyword alphabets (12 pairs, 2 signs, 2 orders, p 1..26, w 0..3) on random texts / frames
    pn = p248(); nd = 3 if fast else 30; okd = 0; nd_cells = 0; r2 = np.random.default_rng(SEEDS['dom'])
    for t in range(nd):
        ct = r2.integers(0, 26, 97).astype(np.int32); S = ident if t == 0 else r2.permutation(97).astype(np.int16); L = one(ct, S)
        for pc in pn.PAIRS:
            for sg in pn.SG:
                for o in pn.OR:
                    for p in (1, 2, 3, 5, 8, 13, 26):
                        for w in range(4):
                            nd_cells += 1; okd += int(L[cellindex(o, p, w)] >= pn.load_scalar(ct, S, pc, sg, o, p, w))
    res['dominance'] = (okd, nd_cells); P(f"GATE dominance over case 248 keyword alphabets: {okd}/{nd_cells}")
    return res

def cp95(k, n):
    from scipy.stats import beta
    lo = 0.0 if k == 0 else beta.ppf(0.025, k, n - k + 1); hi = 1.0 if k == n else beta.ppf(0.975, k + 1, n - k); return float(lo), float(hi)

def run(k4flag):
    global LOG, CT
    smoke = os.environ.get('SMOKE272') == '1'
    if smoke: CT = np.random.default_rng(SEEDS['smoke']).integers(0, 26, 97).astype(np.int32)
    elif not k4flag: sys.exit("K4 only with --k4 (I-545)")
    global NA, NSUB, ND
    if smoke: NA = 3; NSUB = 2000; ND = 200
    LOG = open('run272.log', 'w'); t0 = time.time()
    P(f"afb272 run{' (SMOKE on random text)' if smoke else ''} start {time.strftime('%Y-%m-%d %H:%M:%S %Z')} NA {NA} ND {ND}")
    F = load_frames(); P(f"frames {len(F)}")
    g = tests(fast=smoke); P(f"gates done ({time.time() - t0:.0f}s)")
    # A exact bound: K4 through all frames
    mx, arg, nat = scan(CT, F); P(f"A exact scan over all frames done ({time.time() - t0:.0f}s)")
    # D direct: K4 vs ND shuffles, identity frame
    rngD = np.random.default_rng(SEEDS['D_null']); ident = F[:1]
    Dt = np.stack([CT] + [rngD.permutation(CT).astype(np.int32) for _ in range(ND)]); MD, _, _ = scan(Dt, ident); P(f"D direct done ({time.time() - t0:.0f}s)")
    # A statistical subset: K4 + NA shuffles over a fixed subset of frames
    sub = np.sort(np.random.default_rng(SEEDS['subset']).choice(len(F), NSUB, replace=False)); Fs = np.ascontiguousarray(F[sub])
    rngA = np.random.default_rng(SEEDS['A_null']); At = np.stack([CT] + [rngA.permutation(CT).astype(np.int32) for _ in range(NA)]); MA, _, _ = scan(At, Fs)
    P(f"A subset done ({time.time() - t0:.0f}s)")
    # tables per (p, w): max over the two orders
    tab = []
    for p in range(1, 27):
        for w in range(4):
            ks = [cellindex(o, p, w) for o in ('PT', 'carved')]; M = int(max(mx[0, k] for k in ks))
            dn = MD[1:][:, ks].max(1); dk = int(MD[0, ks].max()); sn = MA[1:][:, ks].max(1); sk = int(MA[0, ks].max())
            fr = int(arg[0, ks[int(np.argmax([mx[0, k] for k in ks]))]])
            nd0 = int((dn < 24).sum()); lo, hi = cp95(nd0, len(dn)); ns0 = int((sn < 24).sum()); slo, shi = cp95(ns0, len(sn))
            tab.append(dict(p=p, w=w, M=M, excl_e=(23 - M if M < 24 else None), frame=fr, K4_direct=dk, direct_null_max=int(dn.max()), direct_null_mean=float(dn.mean()),
                            direct_p=float((1 + (dn >= dk).sum()) / (len(dn) + 1)), pass_direct=nd0 / len(dn), pass_direct_ci=[lo, hi],
                            K4_sub=sk, sub_null_min=int(sn.min()), sub_null_max=int(sn.max()), pass_sub=ns0 / len(sn), pass_sub_ci=[slo, shi]))
    # family on the direct frame: per-cell p over the 208 cells, min-p vs the nulls' own min-p (rank) 
    pc = np.array([(1 + (MD[1:, k] >= MD[0, k]).sum()) / len(MD) for k in range(208)])
    srt = np.sort(MD[1:], axis=0); nn = len(MD)                  # tail counts by searchsorted (vectorised; same value as the direct count)
    def tailp(vals, k): return (1 + (len(srt) - np.searchsorted(srt[:, k], vals, side='left'))) / nn
    nullp = np.stack([tailp(MD[1:, k], k) for k in range(208)], axis=1)
    fam_p = float((1 + (nullp.min(1) <= pc.min()).sum()) / len(MD))
    first24 = {w: next((r['p'] for r in tab if r['w'] == w and r['M'] == 24), None) for w in range(4)}
    summ = dict(smoke=smoke, seeds=SEEDS, NA=NA, ND=ND, NSUB=NSUB, nframes=len(F), gates={k: list(v) for k, v in g.items()}, table=tab, first_p_empty=first24,
                direct_minp=float(pc.min()), direct_family_p=fam_p, wall_s=time.time() - t0,
                cells_empty=int(sum(1 for r in tab if r['M'] == 24)), cells_total=len(tab))
    open('summary272.json', 'w').write(json.dumps(summ, indent=1)); P(f"first p with M=24 per w: {first24}; direct min-p {pc.min():.4f}, family p {fam_p:.3f}; wall {time.time() - t0:.0f}s")

if __name__ == '__main__':
    m = sys.argv[1] if len(sys.argv) > 1 else ''
    if m == 'test': r = tests(); sys.exit(0 if r['recount'][0] == r['recount'][1] and r['plants'][0] == r['plants'][1] and r['dominance'][0] == r['dominance'][1] else 1)
    elif m == 'testfast': r = tests(fast=True); sys.exit(0 if all(v[0] == v[1] for v in r.values()) else 1)
    elif m == 'direct':   # K4 relaxed loads on the identity frame, 208 cells (reduced CI reference); needs --k4
        if '--k4' not in sys.argv: sys.exit("K4 only with --k4 (I-545)")
        L = one(CT, np.arange(97, dtype=np.int16)); print('\n'.join(f"{cellname(k)[0]} p{cellname(k)[1]} w{cellname(k)[2]} {L[k]}" for k in range(208)))
    elif m == 'smoke': os.environ['SMOKE272'] = '1'; run(False)
    elif m == 'run': run('--k4' in sys.argv)
    else: print(__doc__)
