#!/usr/bin/env python3
"""Cycle 259 (case 244, PREREG259): audit slot. I-475 (is case 242 B's order effect real after look-elsewhere and a cipher
null?) and I-481 (LOAD-MISMATCH retro-check of cases 238-243), plus a K104 tie-mass readout on case 242 A.

Statistic of case 242 B, unchanged: S(alph, q) = ln P(CT at the 73 non-crib seats | sparse-key model, trigram English PT
clamped to the cribs) - 73 ln(1/26), from tools/cycle257/ld257.py (imported unchanged), w 2, 10 cells (AZ/KA x q 0.2-0.9).
For a text x and a reference set R of texts with the same 73 letters in random order (crib seats untouched):
  p_cell(x) = (1 + #{r in R: S(r) >= S(x)}) / (|R| + 1);  minp(x) = min over the 10 cells;
  z_cell(x) = (S(x) - mean_R) / sd_R;                      Zmax(x) = max over the 10 cells.
  A1 (primary): K4 Zmax vs a 2,000-shuffle reference; family p_fw = (1 + #{pseudo: Zmax >= K4 Zmax}) / 1,001 over 1,000
     pseudo-K4 texts (fresh shuffles of K4, scored against the same reference); minp version secondary. Power: 20 sparse
     plants per (tableau, q 0.5 / 0.9), each against 100 shuffles of its own letters, detected if Zmax > the calibrated
     q95. Label: p_fw < 0.05 -> ABOVE-SHUFFLE-NULL; p_fw >= 0.05 and power(q 0.9, both tableaux) >= 0.8 -> NO-SIGNAL;
     else INSUFFICIENT-DISCRIMINATION.
  A2 (primary): cipher-generated null. 360 full 97-letter texts (S1-S6 of cn255, period 5-10, K1-K3 English with the
     cribs), each with 100 shuffles of its own 73 letters; Zmax(c). K4's Zmax on the first 100 reference shuffles.
     Pooled p = (1 + #{Zmax(c) >= K4}) / 361. Label: p >= 0.05 -> CIPHER-NULL-EXPLAINS, else SURVIVES-CIPHER-NULL.
  A3/A4 (descriptive): block-local shuffles (which non-crib block carries Zmax); doubled letters and Zmax conditional on
     the doubles count (K105 load-conditioning).
  B (descriptive, I-481): denominator and event count, real vs null mean, for the registered nulls of cases 238-243.
Usage: au259.py smoke SEED   (a cipher text stands in for K4; K4 is never scored)
       au259.py run          (registered run; writes run259.log, summary259.json in the cwd)"""
import hashlib, json, math, os, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'cycle257'))
import ld257 as L
F = L.F; C = L.C
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
SEEDS = dict(smoke=209884, A1_ref=209885, A1_cal=209886, A2_txt=209887, A2_shuf=209888, plants=209889, B=209890, A3=209891)
CELLS = [(a, q) for a in ('AZ', 'KA') for q in L.QS]
NREF = 2000; NCAL = 1000; NNEG = 500; NTXT = 60; NSH = 100; NPL = 20; NPLSH = 100; NA3 = 500; NB = 5000
STRATA = ('S1', 'S2', 'S3', 'S4', 'S5', 'S6')
BLOCKS = dict(B0=(0, 20), B1=(34, 62), B2=(74, 96))
NONCRIB = L.NONCRIB; POS = L.POS; PTC = L.PTC
TOOL_SHA = hashlib.sha256(open(__file__, 'rb').read()).hexdigest()
LOG = None


def P(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True)
    if LOG: LOG.write(s + '\n'); LOG.flush()


class Scorer:
    def __init__(self):
        self.pi, self.T = L.trigram_lm()
        self.E = {c: L.emis(c[0], c[1], L.WB) for c in CELLS}

    def S(self, X):
        """X (n, 97) -> (n, 10) statistic per cell."""
        X = np.atleast_2d(X); out = np.zeros((X.shape[0], len(CELLS)))
        for j, c in enumerate(CELLS):
            for a in range(0, X.shape[0], 4000):
                out[a:a + 4000, j] = L.stat(X[a:a + 4000], self.E[c], self.pi, self.T)
        return out


def shuffles(x, rng, n, idx=NONCRIB):
    Z = np.tile(x, (n, 1))
    for r in range(n): Z[r, idx] = x[idx][rng.permutation(len(idx))]
    return Z


def pvec(sx, sref):
    return (1 + (sref[None, :, :] >= sx[:, None, :] - 1e-12).sum(1)) / (sref.shape[0] + 1)


def zvec(sx, sref):
    return (sx - sref.mean(0)[None, :]) / sref.std(0, ddof=1)[None, :]


def doubles(X):
    X = np.atleast_2d(X); nc = set(NONCRIB.tolist())
    pairs = [i for i in range(96) if i in nc and i + 1 in nc]
    return (X[:, pairs] == X[:, [i + 1 for i in pairs]]).sum(1)


def cipher_texts(rng, s, n):
    p, K, X = C.params(rng, s, n)
    o = rng.integers(0, len(C.ENGI) - 97, n); pt = C.ENGI[o[:, None] + np.arange(97)[None, :]].copy(); pt[:, POS] = PTC
    ct = C.encrypt(s, p, K, X, np.arange(97), pt)
    return ct, pt, (p, K, X)


def gate_rt(rng):
    ok = 0
    for s in STRATA:
        ct, pt, (p, K, X) = cipher_texts(rng, s, 1)
        dec = C.decrypt_scalar(s, int(p[0]), K[0], X[0], ct[0].tolist())
        ok += int(list(dec) == pt[0].tolist() and all(ct[0][POS] == C.encrypt(s, p, K, X, POS, PTC[None, :])[0]))
    return ok


def partA(sc, target, nref, ncal, nneg, ntxt, nsh, npl, na3, tag):
    res = {}
    rr = np.random.default_rng(SEEDS['A1_ref']); R = shuffles(target, rr, nref); sR = sc.S(R)
    rc = np.random.default_rng(SEEDS['A1_cal']); Q = shuffles(target, rc, ncal + nneg); sQ = sc.S(Q)
    s4 = sc.S(target)
    p4 = pvec(s4, sR)[0]; m4 = float(p4.min()); z4 = zvec(s4, sR)[0]; Z4 = float(z4.max())
    pQ = pvec(sQ, sR); mQ = pQ.min(1); ZQ = zvec(sQ, sR).max(1)
    mcal, mneg = mQ[:ncal], mQ[ncal:]; Zcal = ZQ[:ncal]
    pfw = (1 + int((mcal <= m4 + 1e-12).sum())) / (ncal + 1)
    pfwZ = (1 + int((Zcal >= Z4 - 1e-12).sum())) / (ncal + 1)
    negp = np.array([(1 + int((Zcal >= z - 1e-12).sum())) / (ncal + 1) for z in ZQ[ncal:]]); kneg = int((negp <= 0.05).sum())
    from math import comb
    cdf = 0.0; bound = 0
    for k in range(nneg + 1):
        cdf += comb(nneg, k) * 0.05 ** k * 0.95 ** (nneg - k)
        if cdf >= 0.99: bound = k; break
    neg = kneg / nneg
    res['A1'] = dict(p_cell={f"{a}_q{q}": float(v) for (a, q), v in zip(CELLS, p4)}, z_cell={f"{a}_q{q}": float(v) for (a, q), v in zip(CELLS, z4)},
                     minp=m4, Zmax=Z4, p_fw_minp=pfw, p_fw=pfwZ, NEG_k=kneg, NEG_bound=bound, NEG_pass=kneg <= bound,
                     cal_minp_q05=float(np.quantile(mcal, 0.05)),
                     cal_Z_q95=float(np.quantile(Zcal, 0.95)))
    P(f"[{tag}] A1 cell p (vs {nref} shuffles): " + ' '.join(f"{a}{q}:{v:.4f}" for (a, q), v in zip(CELLS, p4)))
    P(f"[{tag}] A1 cell z: " + ' '.join(f"{a}{q}:{v:+.2f}" for (a, q), v in zip(CELLS, z4)))
    P(f"[{tag}] A1 minp {m4:.4f} -> family p_fw {pfw:.4f} (cal q05 of minp {res['A1']['cal_minp_q05']:.4f}); Zmax {Z4:.3f} -> p_fw(Z) {pfwZ:.4f}; "
      f"NEG {kneg}/{nneg} at p_fw(Z) <= 0.05 (bound {bound}: {'PASS' if kneg <= bound else 'FAIL'})")
    # positive control: sparse plants with their own shuffles, Zmax vs the calibrated q95
    rp = np.random.default_rng(SEEDS['plants']); PL = {}
    for alph in ('AZ', 'KA'):
        for q in (0.5, 0.9):
            Zp = []
            for x in L.sparse_plants(rp, npl, alph, q, L.WB):
                Zp.append(float(zvec(sc.S(x), sc.S(shuffles(x, rp, NPLSH)))[0].max()))
            hit = int(sum(z > res['A1']['cal_Z_q95'] for z in Zp)); PL[f"{alph}_q{q}"] = dict(Zmax=Zp, hits=hit, power=hit / npl)
            P(f"[{tag}] power plants {alph} q {q}: Zmax median {np.median(Zp):.2f}, above cal q95 {res['A1']['cal_Z_q95']:.2f}: {hit}/{npl}")
    res['plants'] = PL; pw = min(PL['AZ_q0.9']['power'], PL['KA_q0.9']['power']); res['power_q09'] = pw
    lab = 'ABOVE-SHUFFLE-NULL' if pfwZ < 0.05 else ('NO-SIGNAL' if pw >= 0.8 else 'INSUFFICIENT-DISCRIMINATION')
    res['A1']['label'] = lab
    P(f"[{tag}] A1 label (p_fw {pfwZ:.4f}, power q 0.9 min {pw:.2f}): {lab}")
    # A2 cipher null
    rt = np.random.default_rng(SEEDS['A2_txt']); rs = np.random.default_rng(SEEDS['A2_shuf'])
    Z4_100 = float(zvec(s4, sR[:nsh])[0].max()); A2 = {}; allZ = []; allH = []
    for s in STRATA:
        ct, _, _ = cipher_texts(rt, s, ntxt); Zs = []
        for x in ct:
            Zs.append(float(zvec(sc.S(x), sc.S(shuffles(x, rs, nsh)))[0].max()))
        Zs = np.array(Zs); h = C.hall(ct)[:, 2]; allZ += Zs.tolist(); allH += h.tolist()
        A2[s] = dict(p=(1 + int((Zs >= Z4_100).sum())) / (ntxt + 1), median=float(np.median(Zs)), q95=float(np.quantile(Zs, .95)),
                     n_load_ge11=int((h >= 11).sum()))
        P(f"[{tag}] A2 {s} {C.NAMES[s]}: Zmax median {A2[s]['median']:.2f} q95 {A2[s]['q95']:.2f}; p {A2[s]['p']:.4f}")
    allZ = np.array(allZ); allH = np.array(allH)
    pool = (1 + int((allZ >= Z4_100).sum())) / (len(allZ) + 1)
    rk = lambda v: np.argsort(np.argsort(v)); rho = float(np.corrcoef(rk(allZ), rk(allH))[0, 1])
    res['A2'] = dict(K4_Zmax_100=Z4_100, strata=A2, pooled_p=pool, label='CIPHER-NULL-EXPLAINS' if pool >= 0.05 else 'SURVIVES-CIPHER-NULL',
                     spearman_load_Z=rho, n_load_ge11=int((allH >= 11).sum()),
                     n_load_ge11_Z_ge_K4=int(((allH >= 11) & (allZ >= Z4_100)).sum()))
    P(f"[{tag}] A2 K4 Zmax(100 refs) {Z4_100:.3f}; pooled p {pool:.4f} over {len(allZ)} cipher texts -> {res['A2']['label']}; "
      f"Spearman(load, Zmax) {rho:+.3f}")
    # A3 block-local shuffles (descriptive)
    ra = np.random.default_rng(SEEDS['A3']); A3 = {}
    for b, (lo, hi) in BLOCKS.items():
        idx = np.arange(lo, hi + 1); sB = sc.S(shuffles(target, ra, na3, idx))
        A3[b] = dict(p_cell=[float(v) for v in pvec(s4, sB)[0]], Zmax_vs_block=float(zvec(s4, sB)[0].max()),
                     mean_drop=[float(v) for v in (s4[0] - sB.mean(0))])
        P(f"[{tag}] A3 {b} ({lo}-{hi}) block-shuffle: K4 S - mean " + ' '.join(f"{v:+.2f}" for v in A3[b]['mean_drop'])
          + f"; Zmax vs block {A3[b]['Zmax_vs_block']:.2f}")
    tot = {b: max(A3[b]['mean_drop']) for b in A3}; mb = max(tot, key=tot.get)
    res['A3'] = A3; res['A3_max_influence'] = dict(unit=mb, value=tot[mb])
    P(f"[{tag}] A3 max_influence_unit={mb}; max_influence={tot[mb]:.2f} nats (largest per-cell mean drop)")
    # A4 doubles (descriptive)
    d4 = int(doubles(target)[0]); dR = doubles(R); dC = doubles(Q[:ncal]); sel = dC >= d4
    pc = (1 + int(((Zcal >= Z4 - 1e-12) & sel).sum())) / (1 + int(sel.sum()))
    res['A4'] = dict(doubles=d4, ref_mean=float(dR.mean()), p_doubles=(1 + int((dR >= d4).sum())) / (nref + 1), n_cal_ge=int(sel.sum()),
                     pZ_given_doubles=pc)
    P(f"[{tag}] A4 doubled letters (non-crib adjacent pairs) {d4}; shuffles mean {dR.mean():.2f}, p {res['A4']['p_doubles']:.4f}; "
      f"p_fw(Z) given doubles >= {d4}: {pc:.3f} (n {int(sel.sum())})")
    return res


def partB(ct4):
    """I-481 retro-check: denominator D and event E (load, w 2), real vs null mean."""
    rows = []; rng = np.random.default_rng(SEEDS['B'])
    ekrst = np.isin(PTC, [ord(c) - 65 for c in 'EKRST'])
    def load(ct, pt): d = (ct[:, POS] - pt) % 26; d = np.where(d >= 13, d - 26, d); return (np.abs(d) <= 2)
    real = load(ct4[None, :], PTC[None, :])[0]
    def row(case, null, Dr, Dn, Er, En, n, note=''):
        ratio = Dn / Dr; flag = 'LOAD-MATCHED' if 0.8 <= ratio <= 1.25 else 'LOAD-MISMATCH'
        rows.append(dict(case=case, null=null, D_real=Dr, D_null=Dn, D_ratio=ratio, flag=flag, E_real=Er, E_null=En,
                         E_ratio=(Er / En if En else None), n=n, note=note))
        P(f"B {case:>8} {null:<34} D {Dr:6.2f} vs {Dn:6.2f} (ratio {ratio:.3f}) {flag:<13} E {Er:5.2f} vs {En:5.2f} "
          f"(x{(Er / En if En else float('nan')):.2f}) n {n} {note}")
    # 238 / 239 N1: shuffled K4, PT fixed
    Z = rng.permuted(np.tile(ct4, (NB, 1)), axis=1); m = load(Z, np.tile(PTC, (NB, 1)))
    nS = np.tile(ekrst, (NB, 1)).sum(1)
    row('238/239', 'N1 shuffled K4', 24, 24.0, real.sum(), m.sum(1).mean(), NB, 'seats')
    row('238', 'N1 (n_S of best set EKRST)', ekrst.sum(), nS.mean(), (real & ekrst).sum(), (m & ekrst).sum(1).mean(), NB, 'set')
    # N2: crib letters permuted over the seats, CT fixed
    perm = np.argsort(rng.random((NB, 24)), axis=1); ptp = PTC[perm]; m2 = load(np.tile(ct4, (NB, 1)), ptp)
    e2 = np.isin(ptp, [ord(c) - 65 for c in 'EKRST'])
    row('238/239', 'N2 permuted crib letters', 24, 24.0, real.sum(), m2.sum(1).mean(), NB, 'seats')
    row('238', 'N2 (n_S of best set EKRST)', ekrst.sum(), e2.sum(1).mean(), (real & ekrst).sum(), (m2 & e2).sum(1).mean(), NB, 'set')
    # 240: stored strata means (summary255.json) + conditioning denominators
    s255 = json.load(open(os.path.join(REPO, 'data', 'cycle255', 'summary255.json')))
    for s in ('S1', 'S2', 'S3', 'S4', 'S5', 'S6'):
        st = s255['strata'][s]
        row('240', f"{s} {st['name']} (stored, N {st['N']})", 24, 24.0, real.sum(), st['mean_hall'][2], st['N'],
            f"p|load denominator {st['n_hall2_ge_K4']} (K4: 1)")
    # 241 / 243 drops: fresh cipher draws on the seats (S1), D = 23
    fam = F.Fam(F.POS, PTC.astype(np.int16)); C.PMIN, C.PMAX = 5, 10
    _, H = C.sample(fam, rng, 'S1', 2000)
    ct = np.zeros((2000, 97), np.int64); p, K, X = C.params(rng, 'S1', 2000); ct[:, POS] = C.encrypt('S1', p, K, X, POS, np.tile(PTC, (2000, 1)))
    mm = load(ct, np.tile(PTC, (2000, 1))); Er = np.mean([np.delete(real, j).sum() for j in range(24)])
    En = np.mean([np.delete(mm, j, axis=1).sum(1).mean() for j in range(24)])
    row('241/243', 'drop-one, S1 fresh 2000 (mean over 24)', 23, 23.0, Er, En, 2000, 'seats')
    # 242 A: frame maxima (stored), B: 73 letters
    s257 = json.load(open(os.path.join(REPO, 'data', 'cycle257', 'summary257.json'))); tie = {}
    for k, v in s257['A'].items():
        nm = np.array(v['null_max']); M = v['max']
        tie[k] = dict(M=M, tie_mass=float((nm == M).mean()), p_ge=(1 + int((nm >= M).sum())) / (len(nm) + 1),
                      p_gt=(1 + int((nm > M).sum())) / (len(nm) + 1))
        if k.endswith('w2'): row('242 A', f"{k} frame max, 20 shuffles (stored)", 24, 24.0, M, float(nm.mean()), 20, 'per frame')
    row('242 B', 'N0 / N1 (73 non-crib letters)', 73, 73.0, 0, 0, 2000, 'likelihood, no event count')
    for k, t in tie.items():
        P(f"K104 242 A {k}: K4 max {t['M']}, null mass at K4's value {t['tie_mass']:.2f}, p(>=) {t['p_ge']:.3f}, p(>) {t['p_gt']:.3f}")
    return rows, tie


def main():
    global LOG
    mode = sys.argv[1]; t00 = time.time(); sc = Scorer()
    if mode == 'smoke':
        rng = np.random.default_rng(int(sys.argv[2]))
        P(f"smoke RT {gate_rt(rng)}/6")
        tgt = cipher_texts(rng, 'S1', 1)[0][0]
        partA(sc, tgt, 400, 200, 100, 10, 30, 3, 100, 'smoke')
        P(f"smoke wall {time.time() - t00:.1f} s"); return
    LOG = open('run259.log', 'w'); res = dict(tool_sha=TOOL_SHA, ld257_sha=L.TOOL_SHA, seeds=SEEDS)
    P(f"au259.py {TOOL_SHA[:16]} run start (ld257 {L.TOOL_SHA[:16]})")
    ct4 = L.a2i(L.K4)
    # gate RC: case 242 B recount with its own N1 stream (209873)
    rng1 = np.random.default_rng(L.SEEDS['B_N1']); N1 = np.tile(ct4, (L.NB1, 1))
    for r in range(L.NB1): N1[r, NONCRIB] = ct4[NONCRIB][rng1.permutation(len(NONCRIB))]
    s4 = sc.S(ct4); s1 = sc.S(N1); p1 = pvec(s4, s1)[0]
    s257 = json.load(open(os.path.join(REPO, 'data', 'cycle257', 'summary257.json')))['B']
    rc = all(abs(p1[j] - s257[f"{a}_q{q}"]['p_N1']) < 1e-12 and abs(s4[0, j] - s257[f"{a}_q{q}"]['K4']) < 1e-9 for j, (a, q) in enumerate(CELLS))
    P(f"RC case 242 B recount (N1 209873): " + ' '.join(f"{v:.4f}" for v in p1) + f" -> {'PASS' if rc else 'FAIL'}")
    rt = gate_rt(np.random.default_rng(SEEDS['smoke'])); P(f"RT cipher-text decryption {rt}/6 -> {'PASS' if rt == 6 else 'FAIL'}")
    res['gates'] = dict(RC=rc, RT=rt)
    res['A'] = partA(sc, ct4, NREF, NCAL, NNEG, NTXT, NSH, NPL, NA3, 'K4')
    rows, tie = partB(ct4); res['B'] = rows; res['K104_242A'] = tie
    res['wall_s'] = time.time() - t00
    json.dump(res, open('summary259.json', 'w'), indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o))
    P(f"wall {time.time() - t00:.1f} s")


if __name__ == '__main__':
    main()
