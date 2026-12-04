#!/usr/bin/env python3
"""Cycle 256 (case 241, PREREG256, I-469): robustness audit of case 240's frozen label STRATUM-DEPENDENT.

Reuses tools/cycle255/cn255.py (cipher generators, hall, cp95) and tools/cycle253/fp253.py (statistic T1), both unchanged.
Three registered parts:
  R3 fresh-seed replicate of case 240's primary design (period 5-10, S1-S6 x 20,000, calibration 1,000 per stratum);
  R1 period-window sensitivity: the same six primary strata at period windows W1 1-4, W2 11-16, W3 17-26 (10,000 each,
     calibration 500 per stratum and window);
  R2 leave-one-seat-out (one-letter-error robustness): for each of the 24 crib seats, drop it (23-seat family, its own
     letter sets) and score K4 and a shared cipher-generated null (period 5-10, S1-S6 x 2,000, generated on 24 seats and
     rescored per drop).
Gates: RT (24 full-text plants, 6 strata x 4 windows), G1 (K4 T1 vectorised == brute force, full and per drop),
PPLUS (positive control: a VIG-AZ text with keys in Y..C scored as K4 in every drop), NEG (120 fresh cipher draws
scored as K4 in every drop: share of pooled p <= 0.05 at most 0.08).
Usage: au256.py smoke SEED N (never K4) | au256.py run (writes run256.log, summary256.json, null256.npz in the cwd)."""
import hashlib, json, os, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'cycle255'))
import cn255 as C
F = C.F
SEEDS = dict(plants=209861, r3=209862, r3cal=209863, r1=209864, r1cal=209865, r2=209866, pplus=209867, neg=209868, smoke=209869)
WINDOWS = dict(W0=(5, 10), W1=(1, 4), W2=(11, 16), W3=(17, 26))
N3 = 20000; NCAL3 = 1000; N1W = 10000; NCAL1 = 500; N2 = 2000; NNEG = 20
CAL3_MAX = 0.069; CAL1_MAX = 0.076; NEG_MAX = 0.08; PPLUS_MAX = 0.01
TOOL_SHA = hashlib.sha256(open(__file__, 'rb').read()).hexdigest()
PRIMARY = C.PRIMARY


def setwin(w):
    C.PMIN, C.PMAX = WINDOWS[w]


def gen_seats(rng, s, n):
    """n cipher-generated texts (only the 24 crib seats filled; the statistic reads only those) for stratum s."""
    out = np.zeros((n, 97), np.int64)
    for a in range(0, n, C.BATCH):
        b = min(C.BATCH, n - a)
        p, K, X = C.params(rng, s, b)
        out[a:a + b, C.POS] = C.encrypt(s, p, K, X, C.POS, np.tile(C.PT, (b, 1)))
    return out


def score(fam, ct):
    return np.concatenate([fam.score(ct[a:a + C.BATCH])[0] for a in range(0, len(ct), C.BATCH)])


def label(ps, ks, n, trusted):
    pp = (1 + sum(ks)) / (1 + n * len(ks)); pmax = max(ps)
    if not trusted: return pp, pmax, 'INSUFFICIENT-DISCRIMINATION'
    if pp >= 0.05: return pp, pmax, 'CIPHER-NULL-EXPLAINS'
    if pmax < 0.05: return pp, pmax, 'SURVIVES-CIPHER-NULL'
    return pp, pmax, 'STRATUM-DEPENDENT'


def calib(fam, rng, s, Ts, n):
    Tc = score(fam, gen_seats(rng, s, n)); N = len(Ts)
    return float(np.mean([(1 + (N - np.searchsorted(Ts, x - 1e-9))) / (N + 1) <= 0.05 for x in Tc]))


def plants(fam, rng, P):
    ok = 0; rows = []
    for i, (w, s) in enumerate([(w, s) for w in WINDOWS for s in PRIMARY]):
        setwin(w)
        o = int(rng.integers(0, len(C.ENGI) - 97)); pt = C.ENGI[o:o + 97].copy(); pt[C.POS] = C.PT
        p, K, X = C.params(rng, s, 1)
        ct = C.encrypt(s, p, K, X, np.arange(97), pt[None, :])[0]
        back = C.decrypt_scalar(s, int(p[0]), K[0], X[0], ct.tolist())
        same = bool(np.all(C.encrypt(s, p, K, X, C.POS, C.PT[None, :])[0] == ct[C.POS]))
        tv = fam.score(ct[None, :])[0][0]; tb = F.brute(ct.tolist(), F.POS, C.PT.tolist())
        g = back == pt.tolist() and same and abs(tv - tb) < 1e-9; ok += g
        rows.append(dict(i=i, w=w, s=s, p=int(p[0]), ok=bool(g), T1=float(tv)))
        P(f"plant {i:2d} {w} {s} period {int(p[0])}: round trip {sum(a == b for a, b in zip(back, pt.tolist()))}/97, seat path {'=' if same else '!='}, T1 {tv:.6f} brute {tb:.6f} -> {'PASS' if g else 'FAIL'}")
    return ok, rows


def main():
    fam = F.Fam(F.POS, C.PT.astype(np.int16))
    if sys.argv[1] == 'smoke':
        rng = np.random.default_rng(int(sys.argv[2])); n = int(sys.argv[3]); t = time.time()
        for w in WINDOWS:
            setwin(w)
            for s in PRIMARY: score(fam, gen_seats(rng, s, n))
        drops = [F.Fam(np.delete(np.array(F.POS), j), np.delete(C.PT, j).astype(np.int16)) for j in range(24)]
        x = gen_seats(rng, 'S1', n)
        for d in drops: score(d, x)
        print(f"smoke seed {sys.argv[2]} (never K4; no quantiles printed): 4 windows x 6 strata x {n} + 24 drops x {n} in {time.time() - t:.1f} s")
        return
    t00 = time.time(); log = open('run256.log', 'w')
    log.write(f"# scope: cycle 256 registered run (PREREG256, I-469)\n# text: K4 (97 letters) vs cipher-generated nulls\n"
              f"# input_sha256: {hashlib.sha256(F.K4.encode()).hexdigest()}\n# tool_sha256: {TOOL_SHA}\n"
              f"# cn255_sha256: {C.TOOL_SHA}\n# fp253_sha256: {F.TOOL_SHA}\n")
    def P(*a):
        s = ' '.join(str(x) for x in a); print(s, flush=True); log.write(s + '\n'); log.flush()
    out = {}; store = {}
    ok, rows = plants(fam, np.random.default_rng(SEEDS['plants']), P)
    out['gate_RT'] = dict(passed=ok, n=24, rows=rows); P(f"gate RT: {ok}/24 (PASS iff 24/24)")
    ct0 = F.a2i(F.K4).astype(np.int64)
    TK = float(fam.score(ct0[None, :])[0][0]); tb = F.brute(ct0.tolist(), F.POS, C.PT.tolist())
    g1 = abs(TK - tb) < 1e-9; P(f"K4 T1 {TK:.6f} brute {tb:.6f} G1 {'PASS' if g1 else 'FAIL'}; load {C.hall(ct0[None, :])[0].tolist()}")
    out['K4'] = dict(T1=TK, brute=tb, G1=g1)
    # R3 replicate
    setwin('W0'); ss = np.random.SeedSequence(SEEDS['r3']).spawn(6); cs = np.random.SeedSequence(SEEDS['r3cal']).spawn(6)
    r3 = {}; ks = []; ps = []; cal_ok = True
    for j, s in enumerate(PRIMARY):
        t = time.time(); T = score(fam, gen_seats(np.random.default_rng(ss[j]), s, N3)); Ts = np.sort(T)
        p, k = C.pval(TK, T); sh = calib(fam, np.random.default_rng(cs[j]), s, Ts, NCAL3); cal_ok &= sh <= CAL3_MAX
        r3[s] = dict(k=k, p=p, cp95=list(C.cp95(k + 1, N3 + 1)), calib_share=sh); ks.append(k); ps.append(p); store['R3_' + s] = T.astype(np.float32)
        P(f"R3 {s} {C.NAMES[s]:8s} N {N3}: K4 p {p:.5f} (k {k}); calib {sh:.3f} ({'PASS' if sh <= CAL3_MAX else 'FAIL'})  [{time.time() - t:.1f} s]")
    pp, pm, lab = label(ps, ks, N3, ok == 24 and g1 and cal_ok)
    out['R3'] = dict(strata=r3, pooled=pp, pmax=pm, label=lab, replicated=lab == 'STRATUM-DEPENDENT')
    P(f"R3 pooled p {pp:.5f}, max {pm:.5f}, strata p>=0.05 {[s for s, q in zip(PRIMARY, ps) if q >= 0.05]} -> label {lab} -> {'REPLICATED' if lab == 'STRATUM-DEPENDENT' else 'NOT-REPLICATED'}")
    # R1 windows
    out['R1'] = {}
    for wi, w in enumerate(['W1', 'W2', 'W3']):
        setwin(w); ss = np.random.SeedSequence([SEEDS['r1'], wi]).spawn(6); cs = np.random.SeedSequence([SEEDS['r1cal'], wi]).spawn(6)
        ks = []; ps = []; cal_ok = True; st = {}
        for j, s in enumerate(PRIMARY):
            t = time.time(); X = gen_seats(np.random.default_rng(ss[j]), s, N1W); T = score(fam, X); H = C.hall(X)[:, 2]
            p, k = C.pval(TK, T); sh = calib(fam, np.random.default_rng(cs[j]), s, np.sort(T), NCAL1); cal_ok &= sh <= CAL1_MAX
            sel = H >= 11; pl = None if sel.sum() == 0 else float(np.mean(T[sel] >= TK - 1e-9))
            st[s] = dict(k=k, p=p, calib_share=sh, share_load_ge11=float(sel.mean()), p_given_load=pl); ks.append(k); ps.append(p)
            store[f'R1_{w}_{s}'] = T.astype(np.float32)
            P(f"R1 {w} {WINDOWS[w]} {s} {C.NAMES[s]:8s} N {N1W}: K4 p {p:.5f} (k {k}); share load>=11 {sel.mean():.4f}, p|load {pl}; calib {sh:.3f} ({'PASS' if sh <= CAL1_MAX else 'FAIL'})  [{time.time() - t:.1f} s]")
        pp, pm, lab = label(ps, ks, N1W, ok == 24 and g1 and cal_ok)
        out['R1'][w] = dict(window=WINDOWS[w], strata=st, pooled=pp, pmax=pm, label=lab)
        P(f"R1 {w} pooled p {pp:.5f}, max {pm:.5f}, strata p>=0.05 {[s for s, q in zip(PRIMARY, ps) if q >= 0.05]} -> label {lab}")
    labs = [out['R1'][w]['label'] for w in ['W1', 'W2', 'W3']]
    r1sum = 'INSUFFICIENT-DISCRIMINATION' if 'INSUFFICIENT-DISCRIMINATION' in labs else ('PERIOD-DEPENDENT' if 'SURVIVES-CIPHER-NULL' in labs else 'PERIOD-ROBUST')
    out['R1_summary'] = r1sum; P(f"R1 summary (frozen): {r1sum} {labs}")
    # R2 leave-one-seat-out
    setwin('W0'); ss = np.random.SeedSequence(SEEDS['r2']).spawn(6)
    NULL = [gen_seats(np.random.default_rng(ss[j]), s, N2) for j, s in enumerate(PRIMARY)]
    rp = np.random.default_rng(SEEDS['pplus']); pk = rp.integers(0, 5, 7); ctp = np.zeros(97, np.int64)
    ctp[C.POS] = (C.PT + np.array([24, 25, 0, 1, 2])[pk][C.POS % 7]) % 26
    ns = np.random.SeedSequence(SEEDS['neg']).spawn(6)
    NEG = np.concatenate([gen_seats(np.random.default_rng(ns[j]), s, NNEG) for j, s in enumerate(PRIMARY)])
    drops = []; g1d = True; pplus_ok = True; negp = []
    for j in range(24):
        t = time.time()
        fd = F.Fam(np.delete(np.array(F.POS), j), np.delete(C.PT, j).astype(np.int16))
        tk = float(fd.score(ct0[None, :])[0][0]); bt = F.brute(ct0.tolist(), list(fd.pos), list(fd.pt.tolist())); g = abs(tk - bt) < 1e-9; g1d &= g
        Ts = [score(fd, X) for X in NULL]; allT = np.sort(np.concatenate(Ts))
        ks = [int(np.sum(T >= tk - 1e-9)) for T in Ts]; ps = [(1 + k) / (N2 + 1) for k in ks]
        pp, pm, lab = label(ps, ks, N2, True)
        def pool(x): return (1 + (len(allT) - np.searchsorted(allT, x - 1e-9))) / (len(allT) + 1)
        tp = float(fd.score(ctp[None, :])[0][0]); ppp = pool(tp); pplus_ok &= ppp <= PPLUS_MAX
        tn = fd.score(NEG)[0]; negp.extend([pool(x) for x in tn])
        hl = int(np.sum(np.abs(((ct0[fd.pos] - fd.pt) % 26 + 13) % 26 - 13) <= 2))
        drops.append(dict(seat=int(F.POS[j]), letter=chr(65 + int(C.PT[j])), ct=F.K4[F.POS[j]], T1=tk, brute=bt, load_w2=hl, k=ks, p=ps,
                          pooled=pp, pmax=pm, label=lab, pplus=ppp))
        P(f"R2 drop seat {F.POS[j]:2d} ({chr(65 + int(C.PT[j]))}/{F.K4[F.POS[j]]}): T1 {tk:.6f} brute {'=' if g else '!='}, load {hl}/23; "
          f"p S1..S6 {' '.join(f'{x:.4f}' for x in ps)}; pooled {pp:.5f} -> {lab}; P+ pooled {ppp:.5f}  [{time.time() - t:.1f} s]")
    negs = float(np.mean(np.array(negp) <= 0.05)); neg_ok = negs <= NEG_MAX
    P(f"gate G1 per drop: {'PASS' if g1d else 'FAIL'}; gate P+ (pooled <= {PPLUS_MAX} in all 24 drops): {'PASS' if pplus_ok else 'FAIL'}; "
      f"gate NEG ({len(NEG)} draws x 24 drops, share pooled p <= 0.05 = {negs:.4f} <= {NEG_MAX}): {'PASS' if neg_ok else 'FAIL'}")
    frag = [d['seat'] for d in drops if d['pooled'] >= 0.05]
    r2t = ok == 24 and g1 and g1d and pplus_ok and neg_ok
    r2sum = 'INSUFFICIENT-DISCRIMINATION' if not r2t else ('SEAT-FRAGILE' if frag else 'SEAT-ROBUST')
    nchg = sum(d['label'] != 'STRATUM-DEPENDENT' for d in drops)
    P(f"R2 pooled p range {min(d['pooled'] for d in drops):.5f}-{max(d['pooled'] for d in drops):.5f}; seats with pooled p >= 0.05: {frag}; "
      f"drops whose per-drop label differs from STRATUM-DEPENDENT (descriptive, N {N2}/stratum): {nchg}/24")
    P(f"R2 summary (frozen): {r2sum}")
    out['R2'] = dict(drops=drops, gate_G1=g1d, gate_PPLUS=pplus_ok, gate_NEG=dict(share=negs, passed=neg_ok), fragile_seats=frag,
                     label_changes=nchg, summary=r2sum)
    np.savez_compressed('null256.npz', **store)
    out.update(wall_s=time.time() - t00, tool_sha256=TOOL_SHA, cn255_sha256=C.TOOL_SHA, fp253_sha256=F.TOOL_SHA, seeds=SEEDS)
    json.dump(out, open('summary256.json', 'w'), indent=1, default=float)
    P(f"wall {time.time() - t00:.1f} s")


if __name__ == '__main__':
    main()
