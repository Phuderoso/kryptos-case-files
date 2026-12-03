"""hs250.py -- cycle 250 / case 235 T1 (I-433): own-estimate gate + half-sample (without replacement) intervals
beside the published with-replacement bootstraps of case 218 (analyze232.py) and case 221 (analyze235.py, Hodges-Lehmann).
Written independently of Voynich's audit218.py (not opened). Reads only published repo files.
usage: hs250.py REPO > hs250.txt"""
import sys, os, re, json, math
import numpy as np
REPO = sys.argv[1]
D232 = REPO + "/data/cycle232"; D235 = REPO + "/data/cycle235"
CAL = list(range(209609, 209629))
FILES = ["direct_a", "direct_b", "bank_Q_r10", "all_Q_r10", "bank_V_a", "bank_V_b", "all_V_a", "all_V_b"]
YRE = re.compile(r"^Y model=(\w) p=(\d+) nq=(\d+) n=(\d+) pass=(\d+) max=(-?[\d.]+)")
def units(prefix):
    U = {}
    for f in FILES:
        for l in open(f"{D232}/R/{prefix}_{f}.txt"):
            m = YRE.match(l)
            if not m: continue
            nq, n, mx = int(m[3]), int(m[4]), float(m[6])
            if nq < 10: continue
            u = U.setdefault(nq, [0, -99.0]); u[0] += n; u[1] = max(u[1], mx)
    return U
def pool(Ls):
    P = {}
    for U in Ls:
        for q, (n, mx) in U.items():
            u = P.setdefault(q, [0, -99.0]); u[0] += n; u[1] = max(u[1], mx)
    return P
def pts(U): return [(q, n, mx) for q, (n, mx) in U.items() if n >= 10]
def design(N, q): x = np.log(N); return np.column_stack([np.ones_like(x), x, x * x, q])
def fitpts(texts, levels):
    P = []
    for s in texts: P += pts(cal[s])
    for g in levels:
        if g == 1: continue
        for i in range(0, len(texts) - g + 1, g): P += pts(pool([cal[s] for s in texts[i:i + g]]))
    A = np.array(P, dtype=float)
    b, *_ = np.linalg.lstsq(design(A[:, 1], A[:, 0]), A[:, 2], rcond=None); return b
def stats(b): return [b[1], b[2], b[3]] + [b[1] + 2 * b[2] * math.log(N) for N in (10, 1e3, 1e5, 1e6)]
NAMES = ["b1", "b2", "c", "b(1e1)", "b(1e3)", "b(1e5)", "b(1e6)"]
cal = {s: units(f"null{s}") for s in CAL}
S = json.load(open(D232 + "/summary232.json"))
beta = S["fit"]["beta"]; th = stats(beta)
pub = [S["fit"]["boot"]["b1"], S["fit"]["boot"]["b2"], S["fit"]["boot"]["c"]] + [S["fit"]["boot"]["slope"][k] for k in ("10", "1000.0", "100000.0", "1000000.0")]
# sanity: refit with full design reproduces published beta
bfull = fitpts(CAL, (1, 2, 5, 10, 20)); print("# refit check max|beta - published| = %.3g" % max(abs(bfull - np.array(beta))))
rng = np.random.default_rng(209826); B = 1000; m = 10; HS = []
for _ in range(B):
    sub = list(rng.permutation(CAL)[:m]); HS.append(stats(fitpts(sub, (1, 2, 5, 10))))
HS = np.array(HS); fac = math.sqrt(m / (len(CAL) - m))
print("== case 218 (cycle 232): published with-replacement 95%% vs half-sample m=%d of 20 without replacement, levels 1/2/5/10, B %d, seed 209826, basic form, factor %.3f ==" % (m, B, fac))
print("stat\testimate\tpub_lo\tpub_hi\tcovers_own\ths_lo\ths_hi\twidth_ratio_pub/hs\tshift_halfwidths\tsign_pub\tsign_hs")
cov = 0; narrower = 0; signdiff = 0
def sign(lo, hi): return "+" if lo > 0 else ("-" if hi < 0 else "0")
for j, nm in enumerate(NAMES):
    d = (HS[:, j] - th[j]) * fac
    lo, hi = th[j] - np.percentile(d, 97.5), th[j] - np.percentile(d, 2.5)
    pl, ph = pub[j]; c = pl <= th[j] <= ph; cov += c
    wr = (ph - pl) / (hi - lo); narrower += wr < 1
    sh = ((pl + ph) / 2 - (lo + hi) / 2) / ((hi - lo) / 2)
    sp, shs = sign(pl, ph), sign(lo, hi); signdiff += sp != shs
    print(f"{nm}\t{th[j]:+.6f}\t{pl:+.6f}\t{ph:+.6f}\t{'YES' if c else 'NO'}\t{lo:+.6f}\t{hi:+.6f}\t{wr:.3f}\t{sh:+.3f}\t{sp}\t{shs}")
print(f"gate a (own estimate covered): {cov}/7; published narrower than half-sample: {narrower}/7; sign-class differences: {signdiff}")
# ---- case 221 HL
S5 = json.load(open(D235 + "/summary235.json"))
Rn = np.array([r["R"] for r in S5["nulls"]]); Rc = np.array(sorted(S["bar"]["Rcal"].values()))
hl = float(np.median(np.subtract.outer(Rn, Rc).ravel()))
lg = open(D235 + "/analyze235.log").read(); mm = re.search(r"Hodges-Lehmann shift ([+-][\d.]+) \(bootstrap 95% ([+-][\d.]+)\.\.([+-][\d.]+)", lg)
phl, plo, phi = float(mm[1]), float(mm[2]), float(mm[3])
rng = np.random.default_rng(209827); H = []
for _ in range(2000):
    a = rng.permutation(Rn)[:12]; b = rng.permutation(Rc)[:10]; H.append(np.median(np.subtract.outer(a, b).ravel()))
H = np.array(H); f2 = 1.0  # m/(n-m) = 1 in both samples
lo, hi = hl - np.percentile((H - hl) * f2, 97.5), hl - np.percentile((H - hl) * f2, 2.5)
print("\n== case 221 (cycle 235) Hodges-Lehmann: recomputed %+.4f (log %+.4f); published 95%% %+.4f..%+.4f covers own: %s" % (hl, phl, plo, phi, "YES" if plo <= hl <= phi else "NO"))
print("half-sample m 12/24 nulls x 10/20 calibration, without replacement, B 2000, seed 209827, basic form: %+.4f..%+.4f; width ratio pub/hs %.3f; shift %+.3f half-widths; sign pub %s hs %s"
      % (lo, hi, (phi - plo) / (hi - lo), ((plo + phi) / 2 - (lo + hi) / 2) / ((hi - lo) / 2), sign(plo, phi), sign(lo, hi)))
