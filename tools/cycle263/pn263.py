#!/usr/bin/env python3
"""Cycle 263 (case 248, PREREG263, I-492): periodic key (+) near-identity key with TWO keyed alphabets (Quagmire I / II / IV)
on the 24 crib seats, directly and behind the 330,131-frame bank. Generalises pn260.py (same-alphabet case, case 245).

Model PNI2(plain alphabet P, cipher alphabet C, sign, order, p, w): c = C[(Pi[pt_i] + K[idx(i)] + n_i) mod 26] (V) or
Ci[c] = (K[idx(i)] + n_i - Pi[pt_i]) mod 26 (B); K periodic (free letters), |n_i| <= w except at e exception seats; idx = i mod p
(PT order) or S[i] mod p (carved order). Seat offset d_j = Ci[c] - Pi[pt] (V) or Ci[c] + Pi[pt] (B). Load = sum over key classes
of the max class seats inside one circular window of width 2w+1; a true configuration with e exceptions has load >= 24 - e at its
frame, so K4's maximum M over frames excludes e <= 23 - M (EXACT-EXCL within the model).
Alphabets: AZ, KA (KRYPTOS), PA (PALIMPSEST), AB (ABSCISSA). Pairs (P, C), P != C: Quagmire I (P keyed, C = AZ) 3, II (P = AZ,
C keyed) 3, IV (both keyed, different) 6 = 12 pairs. Regression pairs (AZ,AZ), (KA,KA) reproduce case 245.
  G  gates: plants (12, seed 209908), scalar recount of every K4 argmax cell (2496), regression vs case 245 (K4 M, 416 cells).
  A  exact bound: K4 through all 330,131 frames. Statistic: K4 + NA=40 shuffles (seed 209909) through a fixed random subset of 33,013 frames (seed 209912); family T / Zmax over informative cells.
  D  direct (identity) frame: K4 vs 10,000 shuffles (seed 209911); min-p family correction.
  E  English readout (descriptive).
Usage: pn263.py smoke | run"""
import ctypes, hashlib, json, os, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
K4 = "OBKRUOXOGHULBSOLIFBBWFLRVQQPRNGKSSOTWTQSJQSSEKZZWATJKLUDIAWINFBNYPVTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR"
POS = list(range(21, 34)) + list(range(63, 74))
CRIB = "EASTNORTHEAST" + "BERLINCLOCK"
def keyed(word):
    s = ''
    for c in word + "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        if c not in s: s += c
    return s
ALPHS = dict(AZ="ABCDEFGHIJKLMNOPQRSTUVWXYZ", KA=keyed("KRYPTOS"), PA=keyed("PALIMPSEST"), AB=keyed("ABSCISSA"))
assert ALPHS['KA'] == "KRYPTOSABCDEFGHIJLMNQUVWXZ"
PAIRS = [(p, c) for p in ALPHS for c in ALPHS if p != c]
REG = [('AZ', 'AZ'), ('KA', 'KA')]
def qclass(pc): return 'I' if pc[1] == 'AZ' else ('II' if pc[0] == 'AZ' else 'IV')
BANK = "/home/box/kryptos_support_backup/perms97.bin"; BANK_SHA = "004ffc248d17e1a3fbb918122d580c4a0b2461ab4f4d43f3efbdc2e006e7e862"
QUAD = os.path.join(HERE, '..', '..', 'data', 'support', 'quadgrams.json')
ENGF = os.path.join(HERE, '..', 'cycle232', 'k123_eng.txt')
C260 = os.path.join(HERE, '..', '..', 'data', 'cycle260', 'summary260.json')
SEEDS = dict(plants=209908, A_null=209909, smoke=209910, D_null=209911, subset=209912)
NA = int(os.environ.get('NA263', 40)); NSUB = 33013; ND = 10000; NPL = 12
SG = ('V', 'B'); OR = ('PT', 'carved')
TOOL_SHA = hashlib.sha256(open(__file__, 'rb').read() + open(os.path.join(HERE, 'pn263.c'), 'rb').read()).hexdigest()
LIB = None; LOG = None

def P(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True)
    if LOG: LOG.write(s + '\n'); LOG.flush()
def a2i(s): return np.array([ord(c) - 65 for c in s], np.int32)
def Xi_of(alph):
    Xi = np.zeros(26, np.int32)
    for k, c in enumerate(ALPHS[alph]): Xi[ord(c) - 65] = k
    return Xi
PT = a2i(CRIB); CT = a2i(K4)
SMOKE_RUN = bool(os.environ.get('SMOKE263'))    # I-493: exercise the registered run path (incl. summary writer) on a random text, small sizes
if SMOKE_RUN:
    CT = np.random.default_rng(SEEDS['smoke']).integers(0, 26, 97).astype(np.int32); NA = 3; NSUB = 2000; ND = 200
def lib():
    global LIB
    if LIB is None:
        so = os.path.join(os.getcwd(), 'pn263.so')
        os.system(f"gcc -O2 -march=native -fopenmp -shared -fPIC -o {so} {os.path.join(HERE, 'pn263.c')}")
        LIB = ctypes.CDLL(so)
    return LIB
def ptr(a, t): return a.ctypes.data_as(ctypes.POINTER(t))
def maps(pairs):
    Pi = np.ascontiguousarray(np.concatenate([Xi_of(p) for p, c in pairs]), np.int32)
    Ci = np.ascontiguousarray(np.concatenate([Xi_of(c) for p, c in pairs]), np.int32)
    return Pi, Ci
def load_frames():
    raw = open(BANK, 'rb').read(); assert hashlib.sha256(raw).hexdigest() == BANK_SHA, 'bank sha mismatch'
    B = np.frombuffer(raw, np.int16).reshape(-1, 97); Binv = np.argsort(B, axis=1).astype(np.int16)
    return np.ascontiguousarray(np.concatenate([np.arange(97, dtype=np.int16)[None, :], B, Binv]))
def one(ct, S, pairs, pt=PT):
    nq = len(pairs); out = np.zeros((nq, 2, 2, 26, 4), np.int32); Pi, Ci = maps(pairs)
    lib().one(ptr(np.ascontiguousarray(ct, np.int32), ctypes.c_int), ptr(np.ascontiguousarray(S, np.int16), ctypes.c_int16),
              ctypes.c_int(nq), ptr(Pi, ctypes.c_int), ptr(Ci, ctypes.c_int), ptr(np.ascontiguousarray(pt, np.int32), ctypes.c_int), ptr(out, ctypes.c_int))
    return out
def scan(ct, F, pairs, pt=PT):
    nq = len(pairs); sh = (nq, 2, 2, 26, 4); mx = np.zeros(sh, np.int32); cnt = np.zeros(sh, np.int64); arg = np.zeros(sh, np.int64); Pi, Ci = maps(pairs)
    lib().scan(ptr(np.ascontiguousarray(ct, np.int32), ctypes.c_int), ptr(F, ctypes.c_int16), ctypes.c_long(len(F)), ctypes.c_int(nq),
               ptr(Pi, ctypes.c_int), ptr(Ci, ctypes.c_int), ptr(np.ascontiguousarray(pt, np.int32), ctypes.c_int), ptr(mx, ctypes.c_int), ptr(cnt, ctypes.c_long), ptr(arg, ctypes.c_long))
    return mx, cnt, arg

# ---------- independent scalar recount (plain Python, string indexing, brute force over k) ----------
def seat_d(ct, S, pc, sign, pt=PT):
    XP, XC = ALPHS[pc[0]], ALPHS[pc[1]]; out = []
    for j, i in enumerate(POS):
        s = int(S[i]); c = XC.index(chr(65 + int(ct[s]))); q = XP.index(chr(65 + int(pt[j])))
        out.append((s, i, (c - q) % 26 if sign == 'V' else (c + q) % 26))
    return out
def load_scalar(ct, S, pc, sign, order, p, w, pt=PT):
    classes = {}
    for s, i, d in seat_d(ct, S, pc, sign, pt): classes.setdefault((i if order == 'PT' else s) % p, []).append(d)
    tot = 0
    for ds in classes.values():
        tot += max(sum(1 for d in ds if min((d - k) % 26, (k - d) % 26) <= w) for k in range(26))
    return tot
def best_key(ct, S, pc, sign, order, p, w, pt=PT):
    classes = {}
    for s, i, d in seat_d(ct, S, pc, sign, pt): classes.setdefault((i if order == 'PT' else s) % p, []).append(d)
    return {cl: int(np.argmax([sum(1 for d in ds if min((d - k) % 26, (k - d) % 26) <= w) for k in range(26)])) for cl, ds in classes.items()}
def decrypt(ct, S, pc, sign, order, p, K):
    XP, XC = ALPHS[pc[0]], ALPHS[pc[1]]; out = []
    for i in range(97):
        s = int(S[i]); cl = (i if order == 'PT' else s) % p
        if cl not in K: return None
        c = XC.index(chr(65 + int(ct[s])))
        out.append(XP[(c - K[cl]) % 26] if sign == 'V' else XP[(K[cl] - c) % 26])
    return ''.join(out)
def encrypt(pt, S, pc, sign, order, p, K, n):
    XP, XC = ALPHS[pc[0]], ALPHS[pc[1]]; Pi = Xi_of(pc[0]); ct = np.zeros(97, np.int32)
    for i in range(97):
        s = int(S[i]); kk = K[(i if order == 'PT' else s) % p] + int(n[i])
        v = (Pi[pt[i]] + kk) % 26 if sign == 'V' else (kk - Pi[pt[i]]) % 26
        ct[s] = ord(XC[v]) - 65
    return ct
QG = None
def quad(txt):
    global QG
    if QG is None:
        q = json.load(open(QUAD))['q']; QG = (q, min(q.values()) - 1.0)
    q, fl = QG
    return sum(q.get(txt[i:i + 4], fl) for i in range(len(txt) - 3)) / (len(txt) - 3)
def eng_text():
    e = ''.join(c for c in open(ENGF).read().upper() if 'A' <= c <= 'Z')
    return np.array([ord(c) - 65 for c in e], np.int32)

def plants(F, rng, n=NPL, frame_pool=None):
    ENG = eng_text(); ok = 0; rows = []
    for t in range(n):
        one_err = t >= n // 2
        pc = PAIRS[int(rng.integers(len(PAIRS)))]; sign = SG[int(rng.integers(2))]; order = OR[int(rng.integers(2))]
        gi, oi = SG.index(sign), OR.index(order)
        p = int(rng.integers(1, 14)); w = int(rng.integers(0, 4)); e = int(rng.integers(0, 4))
        fi = 0 if t in (0, n // 2) else int(rng.integers(1, len(F))); S = F[fi]
        o = int(rng.integers(0, len(ENG) - 97)); pt = ENG[o:o + 97].copy(); pt[POS] = PT
        if one_err:
            j = int(rng.integers(24)); pt[POS[j]] = (pt[POS[j]] + int(rng.integers(1, 26))) % 26
        K = [int(x) for x in rng.integers(0, 26, p)]
        nz = np.where(rng.random(97) < 0.8, rng.integers(-w, w + 1, 97), rng.integers(0, 26, 97)); nz[POS] = rng.integers(-w, w + 1, 24)
        for j in rng.choice(24, e, replace=False): nz[POS[j]] = int(rng.choice([v for v in range(26) if min(v, 26 - v) > w]))
        ct = encrypt(pt, S, pc, sign, order, p, K, nz)
        XP, XC = ALPHS[pc[0]], ALPHS[pc[1]]; rt = True      # RT with the true key, independent string-based decrypt
        for i in range(97):
            s = int(S[i]); kk = K[(i if order == 'PT' else s) % p] + int(nz[i]); c = XC.index(chr(65 + int(ct[s])))
            rt &= XP[(c - kk) % 26 if sign == 'V' else (kk - c) % 26] == chr(65 + int(pt[i]))
        need = 24 - e - (1 if one_err else 0)
        Lf = int(one(ct, S, [pc])[0, gi, oi, p - 1, w]); Ls = load_scalar(ct, S, pc, sign, order, p, w)
        sub = F[frame_pool] if frame_pool is not None else F
        mx = max(int(scan(ct, sub, [pc])[0][0, gi, oi, p - 1, w]), Lf)
        g = bool(rt and Lf >= need and mx >= need and Ls == Lf); ok += g
        rows.append(dict(t=t, one_err=one_err, pair=f"{pc[0]}/{pc[1]}", q=qclass(pc), sign=sign, order=order, p=p, w=w, e=e, frame=fi,
                         rt=bool(rt), load=Lf, scalar=Ls, need=need, bank_max=mx, ok=g))
        P(f"plant {t:2d} {'1err ' if one_err else 'exact'} Q{qclass(pc)} P={pc[0]} C={pc[1]} {sign} {order:6s} p{p:2d} w{w} e{e} frame {fi}: RT {'OK' if rt else 'FAIL'}, "
          f"load {Lf} (scalar {Ls}, need >= {need}), bank max {mx} -> {'PASS' if g else 'FAIL'}")
    return ok, rows
def zstats(M):
    n = M.shape[0]; keep = M.max(0) != M.min(0); A = M[:, keep].astype(float); T = np.zeros(n); Z = np.zeros(n)
    for t in range(n):
        o = np.delete(A, t, 0); mu = o.mean(0); sd = np.maximum(o.std(0, ddof=1), 0.5); z = (A[t] - mu) / sd; T[t] = z.mean(); Z[t] = z.max()
    return T, Z, int(keep.sum())
def cname(pc, g, o, p, w): return f"Q{qclass(pc)} {pc[0]}/{pc[1]}-{SG[g]}-{OR[o]} p{p} w{w}"
def famstats(MX, sel):
    """MX (NA+1, nq,2,2,26,4); sel: boolean over nq pairs -> T, Z, p's"""
    flat = MX[:, sel].reshape(MX.shape[0], -1); T, Z, nc = zstats(flat); n = MX.shape[0]
    return dict(informative=nc, T0=float(T[0]), Tmin=float(T[1:].min()), Tmax=float(T[1:].max()), pT=float((1 + (T[1:] >= T[0]).sum()) / n),
                Z0=float(Z[0]), Zmin=float(Z[1:].min()), Zmax=float(Z[1:].max()), pZ=float((1 + (Z[1:] >= Z[0]).sum()) / n),
                above=int((flat[0] > flat[1:].max(0)).sum()), below=int((flat[0] < flat[1:].min(0)).sum()))
def label(f):
    return 'SIGNAL-CANDIDATE' if f['pT'] <= 0.05 and f['pZ'] <= 0.05 else ('NO-SIGNAL' if f['pT'] > 0.05 and f['pZ'] > 0.05 else 'INSUFFICIENT-DISCRIMINATION')

def run():
    global LOG
    LOG = open('run263.log', 'w'); t0 = time.time()
    P(f"pn263 run  tool sha {TOOL_SHA}  start {time.strftime('%Y-%m-%d %H:%M:%S %Z')}  NA {NA}")
    F = load_frames(); P(f"frames {len(F)} (identity + bank + inverses)")
    rngP = np.random.default_rng(SEEDS['plants']); pool = rngP.choice(len(F), 20000, replace=False)
    okp, prow = plants(F, rngP, frame_pool=pool); P(f"GATE plants {okp}/{NPL}  ({time.time() - t0:.0f}s)")
    # regression vs case 245 (K4 only; same-alphabet pairs)
    mxr, _, _ = scan(CT, F, REG); ref = {(r['alph'], r['sign'], r['order'], r['p'], r['w']): r['M'] for r in json.load(open(C260))['A_table']}
    nreg = 0; breg = 0
    for qi, pc in enumerate(REG):
        for g in range(2):
            for o in range(2):
                for p in range(1, 27):
                    for w in range(4):
                        nreg += 1; breg += int(mxr[qi, g, o, p - 1, w]) != ref[(pc[0], SG[g], OR[o], p, w)]
    if SMOKE_RUN: nreg, breg = 1, 0   # random text: regression against K4's published M is meaningless; the kernel regression is in `smoke`
    P(f"GATE regression vs case 245 (K4 M, same-alphabet AZ/AZ and KA/KA, {nreg} cells): {nreg - breg}/{nreg}  ({time.time() - t0:.0f}s)")
    # A exact: K4 through ALL frames (12 pairs)
    mxK, cnK, arK = scan(CT, F, PAIRS); P(f"A exact scan of K4 over all {len(F)} frames done ({time.time() - t0:.0f}s)")
    bad = 0; nchk = 0
    for qi, pc in enumerate(PAIRS):
        for g in range(2):
            for o in range(2):
                for p in range(1, 27):
                    for w in range(4):
                        nchk += 1; bad += load_scalar(CT, F[int(arK[qi, g, o, p - 1, w])], pc, SG[g], OR[o], p, w) != mxK[qi, g, o, p - 1, w]
    P(f"GATE recount {nchk - bad}/{nchk} K4 argmax cells (all frames): scalar brute force = C  ({time.time() - t0:.0f}s)")
    # A statistical: K4 + NA shuffles through a fixed random subset of NSUB frames
    sub = np.sort(np.random.default_rng(SEEDS['subset']).choice(len(F), NSUB, replace=False)); Fs = np.ascontiguousarray(F[sub])
    rngA = np.random.default_rng(SEEDS['A_null']); texts = [CT] + [rngA.permutation(CT).astype(np.int32) for _ in range(NA)]
    R = []
    for ti, t in enumerate(texts):
        R.append(scan(t, Fs, PAIRS))
        if ti % 10 == 0: P(f"  subset scan {ti + 1}/{len(texts)} ({time.time() - t0:.0f}s)")
    MX = np.stack([r[0] for r in R]); CN = np.stack([r[1] for r in R]); AR = np.stack([sub[r[2]] for r in R])
    P(f"A subset scans done ({time.time() - t0:.0f}s)")
    fam = {}
    for name, sel in [('ALL', [True] * len(PAIRS))] + [(f"Q{q}", [qclass(pc) == q for pc in PAIRS]) for q in ('I', 'II', 'IV')]:
        f = famstats(MX, np.array(sel)); f['label'] = label(f); fam[name] = f
        P(f"A family {name}: informative {f['informative']}; T K4 {f['T0']:.3f} nulls {f['Tmin']:.3f}..{f['Tmax']:.3f} p {f['pT']:.3f}; "
          f"Zmax K4 {f['Z0']:.2f} nulls {f['Zmin']:.2f}..{f['Zmax']:.2f} p {f['pZ']:.3f}; K4 above all nulls {f['above']} cells, below {f['below']} -> {f['label']}")
    tab = []
    P("A table: cell | K4 M over all frames (frames at max, first frame) | K4 subset M, subset nulls min..max (mean) | exact exclusion e <=")
    for qi, pc in enumerate(PAIRS):
        for g in range(2):
            for o in range(2):
                for w in range(4):
                    for p in range(1, 27):
                        m = int(mxK[qi, g, o, p - 1, w]); ms = int(MX[0, qi, g, o, p - 1, w]); nl = MX[1:, qi, g, o, p - 1, w]
                        tab.append(dict(P=pc[0], C=pc[1], q=qclass(pc), sign=SG[g], order=OR[o], p=p, w=w, M=m, n_at_max=int(cnK[qi, g, o, p - 1, w]),
                                        frame=int(arK[qi, g, o, p - 1, w]), M_sub=ms, null_min=int(nl.min()), null_max=int(nl.max()), null_mean=float(nl.mean()), excl_e=23 - m))
                        P(f"  {cname(pc, g, o, p, w):34s} M {m:2d} ({tab[-1]['n_at_max']}, f{tab[-1]['frame']}) | subset K4 {ms:2d} nulls {int(nl.min())}..{int(nl.max())} ({nl.mean():.2f}) | e <= {23 - m}")
    rngD = np.random.default_rng(SEEDS['D_null']); I = np.arange(97, dtype=np.int16)
    def direct(t): return one(t, I, PAIRS).reshape(-1)
    Dk = direct(CT); Dn = np.stack([direct(rngD.permutation(CT).astype(np.int32)) for _ in range(ND)])
    pc_ = (1 + (Dn >= Dk[None, :]).sum(0)) / (ND + 1)
    srt = np.sort(Dn, 0); pn = np.empty(Dn.shape)
    for c in range(Dn.shape[1]): pn[:, c] = (ND - np.searchsorted(srt[:, c], Dn[:, c], 'left')) / (ND + 1)   # same (1 + #others >= x)/(ND + 1) convention as K4's p (pn260 divided by ND: not binding there)
    pnull = pn.min(1); kmin = int(np.argmin(pc_)); pfam = (1 + (pnull <= pc_[kmin]).sum()) / (ND + 1)
    qi, g, o, p, w = np.unravel_index(kmin, (len(PAIRS), 2, 2, 26, 4))
    P(f"D direct: K4 min per-cell p {pc_[kmin]:.4f} at {cname(PAIRS[qi], g, o, p + 1, w)} (load {Dk[kmin]}); family (min-p) p {pfam:.3f}; cells p < 0.05: {(pc_ < 0.05).sum()} of {len(pc_)}")
    dfam = {}
    for q in ('I', 'II', 'IV'):
        idx = [k for k in range(len(pc_)) if qclass(PAIRS[np.unravel_index(k, (len(PAIRS), 2, 2, 26, 4))[0]]) == q]
        mn = pn[:, idx].min(1); km = min(idx, key=lambda k: pc_[k]); dfam[q] = dict(minp=float(pc_[km]), pfam=float((1 + (mn <= pc_[km]).sum()) / (ND + 1)))
        P(f"  D class Q{q}: K4 min p {pc_[km]:.4f}; class family p {dfam[q]['pfam']:.3f}")
    def eng_best(ti):
        best = (-99, None, None)
        for qi, pc in enumerate(PAIRS):
            for g in range(2):
                for o in range(2):
                    for p in range(1, 14):
                        for w in (0, 1):
                            fi = int(AR[ti, qi, g, o, p - 1, w]); S = F[fi]
                            K = best_key(texts[ti], S, pc, SG[g], OR[o], p, w); d = decrypt(texts[ti], S, pc, SG[g], OR[o], p, K)
                            if d is None: continue
                            s = quad(''.join(d[i] for i in range(97) if i not in POS))
                            if s > best[0]: best = (s, cname(pc, g, o, p, w) + f" f{fi}", d)
        return best
    EB = [eng_best(t) for t in range(min(NA, 8) + 1)]
    pE = (1 + sum(e[0] >= EB[0][0] for e in EB[1:])) / len(EB)
    P(f"E English (quadgram log10/quad, 73 non-crib letters, argmax frames, p<=13, w 0-1; K4 + {len(EB) - 1} nulls): K4 {EB[0][0]:.3f} at {EB[0][1]}: {EB[0][2]}; "
      f"nulls {min(e[0] for e in EB[1:]):.3f}..{max(e[0] for e in EB[1:]):.3f}; p {pE:.3f} (K1-K3 English ~ -4.4)")
    summ = dict(tool_sha=TOOL_SHA, seeds=SEEDS, NA=NA, frames=len(F), plants=dict(ok=okp, n=NPL, rows=prow), regression=dict(ok=nreg - breg, n=nreg),
                recount=dict(ok=nchk - bad, n=nchk), NSUB=NSUB, A_family=fam, A_table=tab, D=dict(minp=float(pc_[kmin]), cell=cname(PAIRS[qi], g, o, p + 1, w), pfam=float(pfam),
                n_lt_05=int((pc_ < 0.05).sum()), classes=dfam), E=dict(K4=float(EB[0][0]), cell=EB[0][1], text=EB[0][2], nulls=[float(e[0]) for e in EB[1:]], p=float(pE)),
                wall_s=time.time() - t0)
    json.dump(summ, open('summary263.json', 'w'), indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o))
    P(f"end {time.strftime('%Y-%m-%d %H:%M:%S %Z')} wall {time.time() - t0:.0f}s")

def smoke():
    global LOG
    LOG = open('smoke263.txt', 'w'); t0 = time.time(); rng = np.random.default_rng(SEEDS['smoke'])
    P(f"pn263 smoke (seed {SEEDS['smoke']}; K4 never scored)  tool sha {TOOL_SHA}")
    F = load_frames(); bad = 0; n = 0
    for _ in range(6):
        t = rng.integers(0, 26, 97).astype(np.int32); fi = int(rng.integers(len(F))); o = one(t, F[fi], PAIRS)
        for qi, pc in enumerate(PAIRS):
            for g in range(2):
                for oo in range(2):
                    for p in (1, 2, 5, 7, 11, 13, 24, 26):
                        for w in range(4):
                            n += 1; bad += load_scalar(t, F[fi], pc, SG[g], OR[oo], p, w) != o[qi, g, oo, p - 1, w]
    P(f"smoke scalar = C: {n - bad}/{n}")
    t1 = time.time(); mx = scan(rng.integers(0, 26, 97).astype(np.int32), F, PAIRS)[0]
    P(f"smoke one full scan (random text, 12 pairs): {time.time() - t1:.1f}s; max loads w2 p1..8 QI KA/AZ V PT {mx[PAIRS.index(('KA', 'AZ')), 0, 0, :8, 2].tolist()}")
    # regression on a random-frame subset against pn260's own kernel (same alphabets)
    sys.path.insert(0, os.path.join(HERE, '..', 'cycle260')); import pn260 as O
    bad = 0; nn = 0
    for _ in range(6):
        t = rng.integers(0, 26, 97).astype(np.int32); fi = int(rng.integers(len(F)))
        new = one(t, F[fi], REG)
        for qi, a in enumerate(('AZ', 'KA')): nn += new[qi].size; bad += int((new[qi] != O.one(t, F[fi], a)).sum())
    P(f"smoke regression vs pn260 kernel (same-alphabet pairs, all cells, random texts/frames): {nn - bad}/{nn}")
    pool = rng.choice(len(F), 20000, replace=False); okp, _ = plants(F, rng, 12, frame_pool=pool)
    P(f"smoke plants {okp}/12"); 
    # summary writer path (I-493): write a tiny JSON through numpy-safe conversion
    json.dump(dict(okp=int(okp), t=float(time.time() - t0)), open('smoke263_summary.json', 'w')); P(f"smoke wall {time.time() - t0:.0f}s")

if __name__ == '__main__':
    {'smoke': smoke, 'run': run}[sys.argv[1]]()
