#!/usr/bin/env python3
"""Cycle 260 (case 245, PREREG260, I-476): periodic key (+) near-identity key on the 24 crib seats.

Model PNI(alph, sign, order, p, w): c = X[(Xi[pt_i] + K[idx(i)] + n_i) mod 26] (sign V: Vigenere / Quagmire III form; variant
Beaufort is K, n -> -K, -n, same symmetric window) or Xi[c] = (K[idx(i)] + n_i - Xi[pt_i]) mod 26 (sign B: Beaufort proper),
K periodic with period p (free letters), n_i near identity (|n_i| <= w) except at a few "exception" seats. idx(i) = i mod p
(key in PT order: substitution before transposition) or S[i] mod p (key in carved order: transposition first). Frame S from
identity + 165,065 bank rows (perms97.bin) + their inverses; PT position i is carved at S[i].
Seat offset d_j = Xi[c] - Xi[pt] (V) or Xi[c] + Xi[pt] (B); load = sum over key classes of the max number of class seats inside
one window of width 2w+1. A true PNI configuration with e exceptions gives load >= 24 - e at its frame, so K4's maximum M over all
frames excludes every PNI key with e <= 23 - M exceptions (EXACT-EXCL within the model).
  A  K4 + 20 shuffled K4 (seed 209892) through all 330,131 frames, 832 cells (2 alph x 2 sign x 2 order x p 1-26 x w 0-3).
  P  12 plants (seed 209893; 6 with one wrong crib letter), gates: RT, planted load >= need, max over 20,000 random frames
     + the planted frame >= need, scalar recount.
  R  independent recount (brute force over k, Python) of K4's load at its argmax frame in every cell.
  D  direct frame only: K4 vs 10,000 shuffles (seed 209895), per-cell p and the min-p family correction.
  E  English readout (descriptive): best quadgram score of the periodic-key decrypt (n = 0) at the argmax frame, p <= 13,
     w 0-1, K4 vs the 20 nulls.
Usage: pn260.py smoke   (seed 209894; plants and random texts only, K4 is never scored)
       pn260.py run     (registered run; writes run260.log, summary260.json in the cwd)"""
import ctypes, hashlib, json, math, os, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
K4 = "OBKRUOXOGHULBSOLIFBBWFLRVQQPRNGKSSOTWTQSJQSSEKZZWATJKLUDIAWINFBNYPVTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR"
POS = list(range(21, 34)) + list(range(63, 74))          # 0-indexed; 22-34 and 64-74 1-indexed
CRIB = "EASTNORTHEAST" + "BERLINCLOCK"
KA = "KRYPTOSABCDEFGHIJLMNQUVWXZ"
ALPHS = dict(AZ="ABCDEFGHIJKLMNOPQRSTUVWXYZ", KA=KA)
BANK = "/home/box/kryptos_support_backup/perms97.bin"; BANK_SHA = "004ffc248d17e1a3fbb918122d580c4a0b2461ab4f4d43f3efbdc2e006e7e862"
QUAD = os.path.join(HERE, '..', '..', 'data', 'support', 'quadgrams.json')
ENGF = os.path.join(HERE, '..', 'cycle232', 'k123_eng.txt')
SEEDS = dict(A_null=209892, plants=209893, smoke=209894, D_null=209895)
NA = 20; ND = 10000; NPL = 12
AL = ('AZ', 'KA'); SG = ('V', 'B'); OR = ('PT', 'carved'); WS = (0, 1, 2, 3)
TOOL_SHA = hashlib.sha256(open(__file__, 'rb').read()).hexdigest()
LIB = None; LOG = None


def P(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True)
    if LOG: LOG.write(s + '\n'); LOG.flush()


def a2i(s): return np.array([ord(c) - 65 for c in s], np.int32)


def Xi_of(alph):
    X = ALPHS[alph]; Xi = np.zeros(26, np.int32)
    for k, c in enumerate(X): Xi[ord(c) - 65] = k
    return Xi


PT = a2i(CRIB); CT = a2i(K4)


def lib():
    global LIB
    if LIB is None:
        so = os.path.join(os.getcwd(), 'pn260.so')
        os.system(f"gcc -O3 -march=native -fopenmp -shared -fPIC -o {so} {os.path.join(HERE, 'pn260.c')}")
        LIB = ctypes.CDLL(so)
    return LIB


def ptr(a, t): return a.ctypes.data_as(ctypes.POINTER(t))


def load_frames():
    raw = open(BANK, 'rb').read()
    assert hashlib.sha256(raw).hexdigest() == BANK_SHA, 'bank sha mismatch'
    B = np.frombuffer(raw, np.int16).reshape(-1, 97)
    Binv = np.argsort(B, axis=1).astype(np.int16)
    F = np.ascontiguousarray(np.concatenate([np.arange(97, dtype=np.int16)[None, :], B, Binv]))
    return F


def one(ct, S, alph, pt=PT):
    out = np.zeros((2, 2, 26, 4), np.int32); ct = np.ascontiguousarray(ct, np.int32); S = np.ascontiguousarray(S, np.int16)
    lib().one(ptr(ct, ctypes.c_int), ptr(S, ctypes.c_int16), ptr(Xi_of(alph), ctypes.c_int), ptr(np.ascontiguousarray(pt, np.int32), ctypes.c_int), ptr(out, ctypes.c_int))
    return out


def scan(ct, F, alph, pt=PT):
    mx = np.zeros((2, 2, 26, 4), np.int32); cnt = np.zeros((2, 2, 26, 4), np.int64); arg = np.zeros((2, 2, 26, 4), np.int64)
    ct = np.ascontiguousarray(ct, np.int32)
    lib().scan(ptr(ct, ctypes.c_int), ptr(F, ctypes.c_int16), ctypes.c_long(len(F)), ptr(Xi_of(alph), ctypes.c_int),
               ptr(np.ascontiguousarray(pt, np.int32), ctypes.c_int), ptr(mx, ctypes.c_int), ptr(cnt, ctypes.c_long), ptr(arg, ctypes.c_long))
    return mx, cnt, arg


def scan_all(ct, F, pt=PT):
    """-> mx, cnt, arg with shape (2 alph, 2 sign, 2 order, 26, 4)."""
    r = [scan(ct, F, a, pt) for a in AL]
    return tuple(np.stack([x[i] for x in r]) for i in range(3))


# ---------- independent scalar recount (brute force over k, plain Python) ----------
def load_scalar(ct, S, alph, sign, order, p, w, pt=PT):
    X = ALPHS[alph]; classes = {}
    for j, i in enumerate(POS):
        s = int(S[i]); c = X.index(chr(65 + int(ct[s]))); q = X.index(chr(65 + int(pt[j])))
        d = (c - q) % 26 if sign == 'V' else (c + q) % 26
        classes.setdefault((i if order == 'PT' else s) % p, []).append(d)
    tot = 0
    for ds in classes.values():
        best = 0
        for k in range(26):
            n = sum(1 for d in ds if min((d - k) % 26, (k - d) % 26) <= w)
            best = max(best, n)
        tot += best
    return tot


def best_key(ct, S, alph, sign, order, p, w, pt=PT):
    X = ALPHS[alph]; classes = {}
    for j, i in enumerate(POS):
        s = int(S[i]); c = X.index(chr(65 + int(ct[s]))); q = X.index(chr(65 + int(pt[j])))
        classes.setdefault((i if order == 'PT' else s) % p, []).append((c - q) % 26 if sign == 'V' else (c + q) % 26)
    K = {}
    for cl, ds in classes.items():
        sc = [sum(1 for d in ds if min((d - k) % 26, (k - d) % 26) <= w) for k in range(26)]
        K[cl] = int(np.argmax(sc))
    return K


def decrypt(ct, S, alph, sign, order, p, K):
    X = ALPHS[alph]; out = []
    for i in range(97):
        s = int(S[i]); cl = (i if order == 'PT' else s) % p
        if cl not in K: return None
        c = X.index(chr(65 + int(ct[s])))
        out.append(X[(c - K[cl]) % 26] if sign == 'V' else X[(K[cl] - c) % 26])
    return ''.join(out)


QG = None
def quad(txt):
    global QG
    if QG is None:
        q = json.load(open(QUAD))['q']; QG = (q, min(q.values()) - 1.0)
    q, fl = QG
    return sum(q.get(txt[i:i + 4], fl) for i in range(len(txt) - 3)) / (len(txt) - 3)


def encrypt(pt, S, alph, sign, order, p, K, n):
    X = ALPHS[alph]; Xi = Xi_of(alph); ct = np.zeros(97, np.int32)
    for i in range(97):
        s = int(S[i]); kk = K[(i if order == 'PT' else s) % p] + int(n[i])
        v = (Xi[pt[i]] + kk) % 26 if sign == 'V' else (kk - Xi[pt[i]]) % 26
        ct[s] = ord(X[v]) - 65
    return ct


def eng_text():
    e = ''.join(c for c in open(ENGF).read().upper() if 'A' <= c <= 'Z')
    return np.array([ord(c) - 65 for c in e], np.int32)


def plants(F, rng, n=NPL, frame_pool=None):
    ENG = eng_text(); ok = 0; rows = []
    for t in range(n):
        one_err = t >= n // 2
        ai, gi, oi = int(rng.integers(2)), int(rng.integers(2)), int(rng.integers(2))
        alph, sign, order = AL[ai], SG[gi], OR[oi]
        p = int(rng.integers(1, 14)); w = int(rng.integers(0, 4)); e = int(rng.integers(0, 4))
        fi = 0 if t in (0, n // 2) else int(rng.integers(1, len(F)))
        S = F[fi]
        o = int(rng.integers(0, len(ENG) - 97)); pt = ENG[o:o + 97].copy(); pt[POS] = PT
        if one_err:
            j = int(rng.integers(24)); pt[POS[j]] = (pt[POS[j]] + int(rng.integers(1, 26))) % 26
        K = [int(x) for x in rng.integers(0, 26, p)]
        nz = np.where(rng.random(97) < 0.8, rng.integers(-w, w + 1, 97), rng.integers(0, 26, 97))
        nz[POS] = rng.integers(-w, w + 1, 24)
        for j in rng.choice(24, e, replace=False):
            nz[POS[j]] = int(rng.choice([v for v in range(26) if min(v, 26 - v) > w]))
        ct = encrypt(pt, S, alph, sign, order, p, K, nz)
        # RT: decrypt with true K and n
        X = ALPHS[alph]; rt = True
        for i in range(97):
            s = int(S[i]); kk = K[(i if order == 'PT' else s) % p] + int(nz[i]); c = X.index(chr(65 + int(ct[s])))
            v = (c - kk) % 26 if sign == 'V' else (kk - c) % 26
            rt &= X[v] == chr(65 + int(pt[i]))
        need = 24 - e - (1 if one_err else 0)
        Lf = int(one(ct, S, alph)[gi, oi, p - 1, w])
        Ls = load_scalar(ct, S, alph, sign, order, p, w)
        if frame_pool is None:
            mx = int(scan(ct, F, alph)[0][gi, oi, p - 1, w])
        else:
            mx = max(int(scan(ct, F[frame_pool], alph)[0][gi, oi, p - 1, w]), Lf)
        g = bool(rt and Lf >= need and mx >= need and Ls == Lf)
        ok += g
        rows.append(dict(t=t, one_err=one_err, alph=alph, sign=sign, order=order, p=p, w=w, e=e, frame=fi, rt=bool(rt),
                         load=Lf, scalar=Ls, need=need, bank_max=mx, ok=g))
        P(f"plant {t:2d} {'1err ' if one_err else 'exact'} {alph} {sign} {order:6s} p{p:2d} w{w} e{e} frame {fi}: RT {'OK' if rt else 'FAIL'}, "
          f"load {Lf} (scalar {Ls}, need >= {need}), bank max {mx} -> {'PASS' if g else 'FAIL'}")
    return ok, rows


def zstats(M):
    """M (n_texts, cells). Leave-one-out z per text and cell vs the other texts; T = mean z, Zmax."""
    n = M.shape[0]; keep = M.max(0) != M.min(0)
    A = M[:, keep].astype(float); T = np.zeros(n); Z = np.zeros(n)
    for t in range(n):
        o = np.delete(A, t, 0); mu = o.mean(0); sd = np.maximum(o.std(0, ddof=1), 0.5)
        z = (A[t] - mu) / sd; T[t] = z.mean(); Z[t] = z.max()
    return T, Z, int(keep.sum())


def cell_name(a, g, o, p, w): return f"{AL[a]}-{SG[g]}-{OR[o]} p{p} w{w}"


def run():
    global LOG
    LOG = open('run260.log', 'w'); t0 = time.time()
    P(f"pn260 run  tool sha {TOOL_SHA}  start {time.strftime('%Y-%m-%d %H:%M:%S %Z')}")
    F = load_frames(); P(f"frames {len(F)} (identity + bank + inverses)")
    # P: plants first
    rngP = np.random.default_rng(SEEDS['plants']); pool = rngP.choice(len(F), 20000, replace=False)
    okp, prow = plants(F, rngP, frame_pool=pool)   # bank max over 20,000 random frames + the planted frame (declared)
    P(f"GATE plants {okp}/{NPL}  ({time.time() - t0:.0f}s)")
    # A
    rngA = np.random.default_rng(SEEDS['A_null'])
    texts = [CT] + [rngA.permutation(CT).astype(np.int32) for _ in range(NA)]
    R = [scan_all(t, F) for t in texts]
    MX = np.stack([r[0] for r in R]); CN = np.stack([r[1] for r in R]); AR = np.stack([r[2] for r in R])
    P(f"A scans done ({time.time() - t0:.0f}s)")
    # R recount
    bad = 0; nchk = 0
    for a in range(2):
        for g in range(2):
            for o in range(2):
                for p in range(1, 27):
                    for w in range(4):
                        fi = int(AR[0, a, g, o, p - 1, w]); nchk += 1
                        bad += load_scalar(CT, F[fi], AL[a], SG[g], OR[o], p, w) != MX[0, a, g, o, p - 1, w]
    P(f"GATE recount {nchk - bad}/{nchk} K4 argmax cells: scalar brute force = C")
    flat = MX.reshape(NA + 1, -1)
    T, Z, ncell = zstats(flat)
    pT = (1 + (T[1:] >= T[0]).sum()) / (NA + 1); pZ = (1 + (Z[1:] >= Z[0]).sum()) / (NA + 1)
    above = int((flat[0] > flat[1:].max(0)).sum()); below = int((flat[0] < flat[1:].min(0)).sum())
    P(f"A family: informative cells {ncell}; T (mean LOO z) K4 {T[0]:.3f}, nulls {T[1:].min():.3f}..{T[1:].max():.3f}, p {pT:.3f}; "
      f"Zmax K4 {Z[0]:.2f}, nulls {Z[1:].min():.2f}..{Z[1:].max():.2f}, p {pZ:.3f}; K4 above all nulls in {above} cells, below all in {below}")
    P("A table: cell | K4 M (frames at max, first frame) | nulls min..max (mean) | exact exclusion e <=")
    tab = []
    for a in range(2):
        for g in range(2):
            for o in range(2):
                for w in range(4):
                    for p in range(1, 27):
                        m = int(MX[0, a, g, o, p - 1, w]); nl = MX[1:, a, g, o, p - 1, w]
                        tab.append(dict(alph=AL[a], sign=SG[g], order=OR[o], p=p, w=w, M=m, n_at_max=int(CN[0, a, g, o, p - 1, w]),
                                        frame=int(AR[0, a, g, o, p - 1, w]), null_min=int(nl.min()), null_max=int(nl.max()),
                                        null_mean=float(nl.mean()), excl_e=23 - m))
                        P(f"  {cell_name(a, g, o, p, w):22s} M {m:2d} ({int(CN[0, a, g, o, p - 1, w])}, f{int(AR[0, a, g, o, p - 1, w])}) | "
                          f"{int(nl.min())}..{int(nl.max())} ({nl.mean():.2f}) | e <= {23 - m}")
    # D direct
    rngD = np.random.default_rng(SEEDS['D_null'])
    I = np.arange(97, dtype=np.int16)
    def direct(t): return np.stack([one(t, I, a) for a in AL]).reshape(-1)
    Dk = direct(CT); Dn = np.stack([direct(rngD.permutation(CT).astype(np.int32)) for _ in range(ND)])
    pc = (1 + (Dn >= Dk[None, :]).sum(0)) / (ND + 1)
    # null min-p: per-cell upper-tail p of each null among the nulls
    srt = np.sort(Dn, 0); pn = np.empty_like(Dn, dtype=float)
    for c in range(Dn.shape[1]):
        pn[:, c] = (ND - np.searchsorted(srt[:, c], Dn[:, c], 'left')) / ND
    minp_null = pn.min(1); kmin = int(np.argmin(pc)); pfam = (1 + (minp_null <= pc[kmin]).sum()) / (ND + 1)
    a, g, o, p, w = np.unravel_index(kmin, (2, 2, 2, 26, 4))
    P(f"D direct: K4 min per-cell p {pc[kmin]:.4f} at {cell_name(a, g, o, p + 1, w)} (load {Dk[kmin]}); family (min-p) p {pfam:.3f}; "
      f"cells with p < 0.05: {(pc < 0.05).sum()} of {len(pc)}")
    dsel = []
    for a in range(2):
        for g in range(2):
            for p in (1, 2, 3, 4, 5, 6, 7, 8, 13, 26):
                k = np.ravel_multi_index((a, g, 0, p - 1, 2), (2, 2, 2, 26, 4))
                dsel.append(dict(cell=cell_name(a, g, 0, p, 2), load=int(Dk[k]), p=float(pc[k])))
                P(f"  D {cell_name(a, g, 0, p, 2):22s} load {Dk[k]:2d}  p {pc[k]:.4f}")
    # E English readout
    def eng_best(ti):
        best = (-99, None, None)
        for a in range(2):
            for g in range(2):
                for o in range(2):
                    for p in range(1, 14):
                        for w in (0, 1):
                            fi = int(AR[ti, a, g, o, p - 1, w]); S = F[fi]
                            K = best_key(texts[ti], S, AL[a], SG[g], OR[o], p, w)
                            d = decrypt(texts[ti], S, AL[a], SG[g], OR[o], p, K)
                            if d is None: continue
                            s = quad(''.join(d[i] for i in range(97) if i not in POS))
                            if s > best[0]: best = (s, cell_name(a, g, o, p, w) + f" f{fi}", d)
        return best
    EB = [eng_best(t) for t in range(NA + 1)]
    pE = (1 + sum(e[0] >= EB[0][0] for e in EB[1:])) / (NA + 1)
    P(f"E English (quadgram log10/quad on the 73 non-crib letters, best decrypt at argmax frames, p<=13, w 0-1): "
      f"K4 {EB[0][0]:.3f} at {EB[0][1]}: {EB[0][2]}; nulls {min(e[0] for e in EB[1:]):.3f}..{max(e[0] for e in EB[1:]):.3f}; p {pE:.3f} "
      f"(K1-K3 English ~ -4.4; random ~ -6.5 or lower)")
    summ = dict(tool_sha=TOOL_SHA, seeds=SEEDS, frames=len(F), plants=dict(ok=okp, n=NPL, rows=prow),
                recount=dict(ok=nchk - bad, n=nchk), A=dict(T=T.tolist(), Z=Z.tolist(), informative=ncell, pT=pT, pZ=pZ,
                above=above, below=below, table=tab), D=dict(minp=float(pc[kmin]), cell=cell_name(a, g, o, p + 1, w), pfam=pfam,
                n_lt_05=int((pc < 0.05).sum()), sel=dsel), E=dict(K4=EB[0][0], cell=EB[0][1], text=EB[0][2],
                nulls=[e[0] for e in EB[1:]], p=pE), wall_s=time.time() - t0)
    json.dump(summ, open('summary260.json', 'w'), indent=1)
    P(f"end {time.strftime('%Y-%m-%d %H:%M:%S %Z')} wall {time.time() - t0:.0f}s")


def smoke():
    global LOG
    LOG = open('smoke260.txt', 'w'); t0 = time.time(); rng = np.random.default_rng(SEEDS['smoke'])
    P(f"pn260 smoke (seed {SEEDS['smoke']}; K4 never scored)  tool sha {TOOL_SHA}")
    F = load_frames()
    # scalar vs C on random texts and random frames, all cells
    bad = 0; n = 0
    for _ in range(6):
        t = rng.integers(0, 26, 97).astype(np.int32); fi = int(rng.integers(len(F))); a = int(rng.integers(2))
        o = one(t, F[fi], AL[a])
        for g in range(2):
            for oo in range(2):
                for p in (1, 2, 5, 7, 11, 13, 24, 26):
                    for w in range(4):
                        n += 1; bad += load_scalar(t, F[fi], AL[a], SG[g], OR[oo], p, w) != o[g, oo, p - 1, w]
    P(f"smoke scalar = C: {n - bad}/{n}")
    t1 = time.time(); mx = scan_all(rng.integers(0, 26, 97).astype(np.int32), F)[0]
    P(f"smoke one full scan (random text): {time.time() - t1:.1f}s; max loads w2 p1..8 AZ-V-PT {mx[0, 0, 0, :8, 2].tolist()}")
    pool = rng.choice(len(F), 20000, replace=False)
    okp, _ = plants(F, rng, 12, frame_pool=pool)
    P(f"smoke plants {okp}/12 (bank max over 20,000 random frames + planted frame)")
    P(f"smoke wall {time.time() - t0:.0f}s")


if __name__ == '__main__':
    {'smoke': smoke, 'run': run}[sys.argv[1]]()
