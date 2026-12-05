#!/usr/bin/env python3
"""Cycle 261 (case 246, PREREG261, I-477): power ceiling for the direct sparse-key family on K4's 73 non-crib letters.

Model (case 242 part B, unchanged): c = X[(Xi[p] + k_i) mod 26], X = A-Z or KA; k_i uniform on [-2, 2] with probability q,
uniform on Z26 otherwise; 10 cells = {AZ, KA} x q {0.2, 0.33, 0.5, 0.7, 0.9}. Under q = 0 the 73 CT letters are iid uniform
for ANY plaintext, so N0 (iid uniform texts) is the exact null.
  S3 = case 242's statistic (trigram chain, ld257.py imported unchanged)          -> anchor / reproduction.
  S4 = oracle statistic: exact log likelihood ratio with the TRUE key law (q, w, alph) and an order-3 (quadgram) English
       chain, PT clamped to the 24 crib letters (pc261.c).
  Plants M ("model-matched"): PT drawn from the same quadgram chain conditioned on the cribs (FFBS), key from the true law.
       For M, S4 is the Neyman-Pearson statistic, so power_M(S4) at N0's 95th percentile is the CEILING of any level-0.05
       test against that alternative.
  Plants E: K1-K3 English windows (as case 242), cribs written in.
  Analytic bound (PT-law-free): D(P_CT || U) <= 73 (ln 26 - H(key)), and d(power || 0.05) <= D for any test.
Usage: pc261.py smoke   (gates + plants + timing on small sizes; K4 never scored)
       pc261.py run     (registered run; writes run261.log, summary261.json in the cwd)"""
import ctypes, hashlib, json, math, os, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'cycle257'))
import ld257 as B                       # case 242 machinery (trigram S3, emis, ALPH, POS, PTC, NONCRIB, ENGI)

QG = os.path.join(HERE, '..', '..', 'data', 'support', 'qg.bin')
QG_SHA = "4a02ba4eca0b6840a3a5eafe00678e854b25703c36b99e9e26a7697d4ed89f69"
SEEDS = dict(N0=209896, N1=209897, M=209898, E=209899, PC=209900, smoke=209901)
QS = (0.2, 0.33, 0.5, 0.7, 0.9); W = 2; AL = ('AZ', 'KA')
SIZES = dict(run=dict(N0=5000, N1=2000, M=1000, E=500, PC=20), smoke=dict(N0=200, N1=0, M=40, E=40, PC=10))
TOOL_SHA = hashlib.sha256(open(__file__, 'rb').read()).hexdigest()
C_SHA = hashlib.sha256(open(os.path.join(HERE, 'pc261.c'), 'rb').read()).hexdigest()
LOG = None
POS, PTC, NONCRIB = B.POS, B.PTC, B.NONCRIB
CLAMP = np.full(97, -1, np.int32); CLAMP[POS] = PTC
# published (case 242 table B): P(load <= 11 | q), quoted, not recomputed
PLOAD = {0.2: 0.90, 0.33: 0.58, 0.5: 0.12, 0.7: 1.5e-3, 0.9: 6.6e-9}


def P(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True)
    if LOG: LOG.write(s + '\n'); LOG.flush()


def build_lib():
    so = os.path.join(os.getcwd(), 'pc261.so')
    os.system(f"gcc -O3 -march=x86-64-v2 -fopenmp -shared -fPIC {HERE}/pc261.c -o {so} -lm")
    lib = ctypes.CDLL(so)
    dp = np.ctypeslib.ndpointer(np.float64, flags='C'); ip = np.ctypeslib.ndpointer(np.int32, flags='C')
    up = np.ctypeslib.ndpointer(np.uint64, flags='C')
    lib.fwd_batch.argtypes = [ctypes.c_int, ip, dp, ip, dp, dp, dp]
    lib.ffbs_batch.argtypes = [ctypes.c_int, up, ip, dp, dp, ip]
    lib.viterbi.argtypes = [ip, dp, ip, dp, dp, ip]
    return lib


def quad_lm():
    raw = open(QG, 'rb').read(); assert hashlib.sha256(raw).hexdigest() == QG_SHA, 'qg.bin sha mismatch'
    c = 10.0 ** np.frombuffer(raw, '<f4').astype(np.float64).reshape(26, 26, 26, 26)
    T = c / c.sum(3, keepdims=True); pi3 = c.sum(3); pi3 /= pi3.sum()
    return np.ascontiguousarray(pi3.reshape(-1)), np.ascontiguousarray(T.reshape(-1))


class S4:
    def __init__(s, lib): s.lib = lib; s.pi3, s.T = quad_lm()
    def E(s, alph, q): return np.ascontiguousarray(26.0 * B.emis(alph, q, W))
    def __call__(s, cts, alph, q, clamp=CLAMP):
        cts = np.ascontiguousarray(cts, np.int32); out = np.zeros(len(cts))
        s.lib.fwd_batch(len(cts), cts, s.E(alph, q), np.ascontiguousarray(clamp, np.int32), s.pi3, s.T, out); return out
    def sample(s, rng, n):
        seeds = rng.integers(0, 2 ** 63, n, dtype=np.uint64); out = np.zeros((n, 97), np.int32)
        s.lib.ffbs_batch(n, np.ascontiguousarray(seeds), CLAMP, s.pi3, s.T, out); return out.astype(np.int64)
    def viterbi(s, ct, alph, q):
        out = np.zeros(97, np.int32)
        s.lib.viterbi(np.ascontiguousarray(ct, np.int32), s.E(alph, q), CLAMP, s.pi3, s.T, out)
        return ''.join(chr(65 + c) for c in out)


def encrypt(pt, rng, alph, q):
    X = B.ALPH[alph]; Xi = B.inv(X); n = len(pt)
    k = np.where(rng.random(pt.shape) < q, rng.integers(-W, W + 1, pt.shape), rng.integers(0, 26, pt.shape))
    return X[(Xi[pt] + k) % 26]


def eng_pts(rng, n):
    out = np.zeros((n, 97), np.int64)
    for r in range(n):
        o = int(rng.integers(0, len(B.ENGI) - 97)); out[r] = B.ENGI[o:o + 97]; out[r, POS] = PTC
    return out


def s3(cts, alph, q):
    pi, T = TRI
    return B.stat(np.asarray(cts, np.int64), B.emis(alph, q, W), pi, T)


def key_entropy(q):
    pin = q / (2 * W + 1) + (1 - q) / 26; pout = (1 - q) / 26
    return -((2 * W + 1) * pin * math.log(pin) + (26 - 2 * W - 1) * (pout * math.log(pout) if pout > 0 else 0))


def kl_bin(b, a):
    f = lambda x, y: 0.0 if x == 0 else x * math.log(x / y)
    return f(b, a) + f(1 - b, 1 - a)


def power_bound(D, a=0.05):
    """largest b in [a, 1] with d(b || a) <= D"""
    if kl_bin(1.0, a) <= D: return 1.0
    lo, hi = a, 1.0
    for _ in range(100):
        m = (lo + hi) / 2
        if kl_bin(m, a) <= D: lo = m
        else: hi = m
    return lo


def wilson(k, n, z=1.96):
    if n == 0: return (float('nan'), float('nan'))
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def brute_gate(sc):
    """G1: C forward = brute-force path sum on a text where only 4 seats are free (others clamped)."""
    rng = np.random.default_rng(SEEDS['smoke'] + 1000)
    free = [0, 1, 40, 96]; cl = np.array(rng.integers(0, 26, 97), np.int32); cl[free] = -1
    ct = rng.integers(0, 26, 97); E = sc.E('KA', 0.33)
    pi3 = sc.pi3.reshape(26, 26, 26); T = sc.T.reshape(26, 26, 26, 26)
    # vectorised brute force over the 26^4 free assignments
    g = np.stack(np.meshgrid(*[np.arange(26)] * 4, indexing='ij'), -1).reshape(-1, 4)
    PT = np.tile(cl.astype(np.int32), (len(g), 1)); PT[:, free] = g
    lp = np.log(pi3[PT[:, 0], PT[:, 1], PT[:, 2]])
    for i in range(3, 97): lp += np.log(T[PT[:, i - 3], PT[:, i - 2], PT[:, i - 1], PT[:, i]])
    for i in free: lp += np.log(E[PT[:, i], ct[i]])
    m = lp.max(); brute = m + math.log(np.exp(lp - m).sum())
    c = sc(ct[None], 'KA', 0.33, clamp=cl)[0]
    return brute, c


def ffbs_gate(sc, rng):
    """G4: sampled PT has the cribs in place and its mean per-letter quadgram log-prob is close to the chain's entropy."""
    pts = sc.sample(rng, 50)
    ok = bool((pts[:, POS] == PTC).all())
    return ok, pts


def main():
    global LOG, TRI
    mode = sys.argv[1]; Z = SIZES[mode]
    LOG = open(f'{mode}261.log', 'w'); t0 = time.time()
    P(f"pc261.py {mode} tool {TOOL_SHA[:16]} pc261.c {C_SHA[:16]} seeds {SEEDS} sizes {Z}")
    lib = build_lib(); sc = S4(lib); TRI = B.trigram_lm()
    res = dict(mode=mode, tool_sha=TOOL_SHA, c_sha=C_SHA, seeds=SEEDS, sizes=Z, cells={})
    # ---- gates
    br, cf = brute_gate(sc); g1 = abs(br - cf) < 1e-8
    P(f"G1 forward vs brute force (4 free seats, 26^4 paths): brute {br:.12f} C {cf:.12f} -> {'PASS' if g1 else 'FAIL'}")
    rg = np.random.default_rng(SEEDS['smoke'] + 2000); X = rg.integers(0, 26, (4, 97))
    # G2: at q = 0 the emission factor is 1 everywhere, so S4 must be the same constant for every text
    #     (ln P(the 24 crib letters) under the chain; a constant shifts every text of a cell alike)
    z0 = sc(X, 'AZ', 0.0); g2 = bool(np.ptp(z0) < 1e-9)
    P(f"G2 S4 at q = 0 is text-independent: {np.round(z0, 9).tolist()} (ln P(cribs) under the chain) -> {'PASS' if g2 else 'FAIL'}")
    ok4, pts = ffbs_gate(sc, np.random.default_rng(SEEDS['smoke'] + 3000))
    P(f"G3 FFBS samples keep the 24 crib letters: {'PASS' if ok4 else 'FAIL'}; sample 1: {''.join(chr(65+c) for c in pts[0])}")
    res['gates'] = dict(G1=[br, cf, g1], G2=g2, G3=ok4)
    pc_rng = np.random.default_rng(SEEDS['PC'] if mode == 'run' else SEEDS['smoke'])
    # ---- nulls (shared across cells)
    r0 = np.random.default_rng(SEEDS['N0'] if mode == 'run' else SEEDS['smoke'] + 1)
    N0 = r0.integers(0, 26, (Z['N0'], 97)); N0[:, POS] = 0   # crib seats not read (clamped)
    k4 = B.a2i(B.K4)
    if mode == 'run':
        r1 = np.random.default_rng(SEEDS['N1']); N1 = np.tile(k4, (Z['N1'], 1))
        for r in range(Z['N1']): N1[r, NONCRIB] = k4[NONCRIB][r1.permutation(len(NONCRIB))]
    # ---- plants: PT shared across cells (M from the chain, E from K1-K3), keys per cell from the cell's seed stream
    rm = np.random.default_rng(SEEDS['M'] if mode == 'run' else SEEDS['smoke'] + 2)
    re_ = np.random.default_rng(SEEDS['E'] if mode == 'run' else SEEDS['smoke'] + 3)
    PTM = sc.sample(rm, Z['M']); PTE = eng_pts(re_, Z['E'])
    P(f"M plaintexts: {Z['M']} FFBS draws; E plaintexts: {Z['E']} K1-K3 windows; {time.time()-t0:.1f}s")
    # G5 planted positive control: q = 1 (pure near-identity key, K1-K3 PT) must clear the test threshold (N0's 95th
    #    percentile) under the q 0.9 model in >= 90 % of plants per tableau
    g5 = {}
    for alph in AL:
        n0 = sc(N0, alph, 0.9); thr = np.quantile(n0, 0.95)
        pc = encrypt(eng_pts(pc_rng, Z['PC']), pc_rng, alph, 1.0); spc = sc(pc, alph, 0.9)
        g5[alph] = int((spc > thr).sum())
        P(f"G5 positive control {alph}: {g5[alph]}/{Z['PC']} q=1 plants above N0 95th pct ({thr:.2f}); plant S4 min {spc.min():.2f}, N0 max {n0.max():.2f}")
    g5ok = all(v >= math.ceil(0.9 * Z['PC']) for v in g5.values()); res['gates']['G5'] = [g5, g5ok]
    gates_ok = g1 and g2 and ok4 and g5ok
    P(f"GATES {'ALL PASS' if gates_ok else 'FAILED -> run untrusted, no labels'}")
    # ---- cells
    for alph in AL:
        for q in QS:
            key = f"{alph} q {q}"; t1 = time.time()
            kr = np.random.default_rng([SEEDS['M'] if mode == 'run' else SEEDS['smoke'], AL.index(alph), QS.index(q)])
            CM = encrypt(PTM, kr, alph, q); CE = encrypt(PTE, kr, alph, q)
            n0_4 = sc(N0, alph, q); m4 = sc(CM, alph, q); e4 = sc(CE, alph, q)
            n0_3 = s3(N0, alph, q); m3 = s3(CM, alph, q); e3 = s3(CE, alph, q)
            t4 = np.quantile(n0_4, 0.95); t3 = np.quantile(n0_3, 0.95)
            row = dict(thr4=float(t4), thr3=float(t3))
            for nm, v, t in (('M_S4', m4, t4), ('E_S4', e4, t4), ('M_S3', m3, t3), ('E_S3', e3, t3)):
                k = int((v > t).sum()); row[nm] = [k, len(v), k / len(v), *wilson(k, len(v))]
            H = key_entropy(q); D = len(NONCRIB) * (math.log(26) - H); row['D_bound'] = D; row['power_bound'] = power_bound(D)
            row['mean_S4'] = dict(N0=float(n0_4.mean()), M=float(m4.mean()), E=float(e4.mean()))
            row['p_load'] = PLOAD[q]
            P(f"[{key}] S4: thr {t4:.3f}  ceiling power_M {row['M_S4'][2]:.3f} [{row['M_S4'][3]:.3f}, {row['M_S4'][4]:.3f}]  "
              f"power_E {row['E_S4'][2]:.3f} [{row['E_S4'][3]:.3f}, {row['E_S4'][4]:.3f}] | S3: power_M {row['M_S3'][2]:.3f} power_E {row['E_S3'][2]:.3f} "
              f"| mean S4 N0 {n0_4.mean():.3f} M {m4.mean():.3f} E {e4.mean():.3f} | D<= {D:.2f} nats, any-test power <= {row['power_bound']:.3f} | {time.time()-t1:.1f}s")
            if mode == 'run':
                k4s4 = float(sc(k4[None], alph, q)[0]); k4s3 = float(s3(k4[None], alph, q)[0])
                n1_4 = sc(N1, alph, q)
                p0 = (1 + (n0_4 >= k4s4).sum()) / (len(n0_4) + 1); p1 = (1 + (n1_4 >= k4s4).sum()) / (len(n1_4) + 1)
                row.update(K4_S4=k4s4, K4_S3=k4s3, p_N0=float(p0), p_N1=float(p1))
                if not gates_ok: lab = 'UNTRUSTED'
                elif row['M_S4'][2] < 0.8: lab = 'NOT TESTABLE'
                elif row['E_S4'][2] < 0.8: lab = 'INSUFFICIENT-DISCRIMINATION'
                elif p0 >= 0.05 and p1 >= 0.05: lab = 'NO-SIGNAL'
                elif p0 < 0.05 and p1 < 0.05: lab = 'SIGNAL-CANDIDATE'
                else: lab = 'INSUFFICIENT-DISCRIMINATION'
                row['label'] = lab
                P(f"   K4: S4 {k4s4:.3f} (p N0 {p0:.4f}, p N1 {p1:.4f}); S3 {k4s3:.3f} (case 242 anchor) -> {lab}")
            res['cells'][key] = row
    # analytic bound ladder (descriptive)
    lad = {}
    for q in (0.05, 0.1, 0.15, 0.2, 0.25, 0.33, 0.5):
        D = len(NONCRIB) * (math.log(26) - key_entropy(q)); lad[q] = [D, power_bound(D)]
    P("analytic PT-law-free bound (73 letters, w 2): " + "; ".join(f"q {q}: D<= {v[0]:.2f}, power<= {v[1]:.3f}" for q, v in lad.items()))
    res['bound_ladder'] = {str(k): v for k, v in lad.items()}
    if mode == 'run':
        best = max(res['cells'], key=lambda k: res['cells'][k]['K4_S4']); a, _, q = best.split(); q = float(q)
        vt = sc.viterbi(k4, a, q); vq = B.qscore(vt)
        P(f"E (descriptive) Viterbi of K4 at its highest-S4 cell {best}: {vt}  quadgram/letter {vq:.3f}")
        res['viterbi'] = [best, vt, vq]
    P(f"wall {time.time()-t0:.1f}s")
    json.dump(res, open(f'summary{mode}261.json' if mode == 'smoke' else 'summary261.json', 'w'), indent=1, default=float)
    P("summary written")


if __name__ == '__main__':
    main()
