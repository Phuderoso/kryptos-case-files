"""hsbias251.py -- cycle 251, case 235 addendum (owed from c250): centering of the hs250 half-sample intervals.
= tools/cycle250/hs250.py (same replicates: rng seed 209826, B 1000, m 10 of 20 calibration texts, levels 1/2/5/10) plus BIAS lines:
for each statistic, the bias of the half-sample replicates (mean theta* - theta_hat, in half-widths of the basic interval) and the
interval re-centred at the replicate mean (Voynich's convention) instead of at theta_hat (hs250's basic convention), with the
shift of the published interval's centre in half-widths. Ad hoc on 2026-12-03 05:04 PT (/tmp/hsbias.py), versioned here unchanged
except for this docstring. Reads only published repo files.
usage: hsbias251.py REPO > hsbias251.txt"""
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
for j, nm in enumerate(NAMES):
    d = (HS[:, j] - th[j]) * fac
    lo, hi = th[j] - np.percentile(d, 97.5), th[j] - np.percentile(d, 2.5)
    hw = (hi - lo) / 2; bias = HS[:, j].mean() - th[j]
    d2 = (HS[:, j] - HS[:, j].mean()) * fac
    lo2, hi2 = th[j] - np.percentile(d2, 97.5), th[j] - np.percentile(d2, 2.5)
    pl, ph = pub[j]
    print("BIAS %s meanθ*-θ̂=%+.6f (%+.3f hw) | mean-centred [%+.6f,%+.6f] shift %+.3f" % (nm, bias, bias/hw, lo2, hi2, ((pl+ph)/2-(lo2+hi2)/2)/((hi2-lo2)/2)))
