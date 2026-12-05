#!/usr/bin/env python3
"""Cycle 262 (case 247, PREREG262, audit slot).
Part A (I-489, Voynich C149): exact vs Monte Carlo for case 240's cipher strata. ex262.c computes the exact distribution of the
  case 238 statistic T1 for a fixed period and alphabet (DP over key residue classes for Vigenere A-Z, direct enumeration of all
  26^p keys otherwise). Gate R regenerates case 240's 120,000 stored null replicates (seed 209857 parameter streams) and rescoring
  them with the independent C statistic must reproduce the stored T1 and load.
Part B (I-490 K107 / I-496 K108): case 238's binomial tails against the post-filter (load-preserving) null: K4's 24 seat offsets
  permuted over the seats (the load at every w is kept exactly). Exact hypergeometric for F0; G-SIZE of the nominal binomial cell
  test and of case 238's family decision under that null; positive / negative controls.
Usage: au262.py smoke | au262.py run (writes run262.log and summary262.json in the cwd)."""
import hashlib, json, math, os, subprocess, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'cycle255')); sys.path.insert(0, os.path.join(HERE, '..', 'cycle253'))
import cn255 as C
import fp253 as F
EX = os.path.join(HERE, 'ex262')
SEEDS = dict(kw=209902, mc=209903, perm=209904, plants=209905, neg=209906, smoke=209907)
NULL255 = os.environ.get('NULL255', os.path.join(HERE, '..', '..', 'data', 'cycle262', 'support', 'null255.npz'))
OMP = os.environ.get('OMP_NUM_THREADS', '3')
AZ = list(range(26)); KAX = [ord(c) - 65 for c in C.KA]
FORMS = dict(S1='vig', S2='beau', S3='q3', S4='q3', S5='q1', S6='q2')
LOG = []
def P(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); LOG.append(s)

def ex(mode, form, p, X, TK):
    t = time.time()
    out = subprocess.run([EX, mode, form, str(p)] + [str(x) for x in X] + [repr(TK)], capture_output=True, text=True,
                         env=dict(os.environ, OMP_NUM_THREADS=OMP), check=True).stdout.split()
    d = {}
    for i in range(0, len(out) - 1):
        if out[i] in ('total', 'ge', 'l11', 'gel11', 'states'): d[out[i]] = int(out[i + 1])
        if out[i] in ('P_ge', 'P_l11', 'P_ge_given_l11', 'median', 'q95', 'q99'): d[out[i]] = float(out[i + 1])
    d['sec'] = round(time.time() - t, 1); return d

def cscore(form, rows):
    """rows: list of (p, X[26], K[p]) -> arrays T1, load (independent C statistic)."""
    inp = '\n'.join(' '.join(str(int(v)) for v in [p] + list(X) + list(K[:p])) for p, X, K in rows) + '\n'
    out = subprocess.run([EX, 'score', form, '5'] + ['0'] * 26, input=inp, capture_output=True, text=True, check=True).stdout.split('\n')
    a = np.array([[float(x) for x in l.split()] for l in out if l.strip()]); return a[:, 0], a[:, 1].astype(int)

def cp(k, n, conf):
    from math import lgamma, log, exp, log1p
    LG = [lgamma(i + 1) for i in range(n + 1)]; al = (1 - conf) / 2
    def cdf(kk, q):
        if kk < 0: return 0.0
        lp = np.array([LG[n] - LG[j] - LG[n - j] + j * log(q) + (n - j) * log1p(-q) for j in range(kk + 1)]); m = lp.max()
        return float(exp(m) * np.exp(lp - m).sum())
    def solve(f):
        lo, hi = 0.0, 1.0
        for _ in range(60):
            mid = (lo + hi) / 2
            if f(mid): hi = mid
            else: lo = mid
        return (lo + hi) / 2
    lo = 0.0 if k == 0 else solve(lambda q: 1 - cdf(k - 1, q) >= al)
    hi = 1.0 if k == n else solve(lambda q: cdf(k, q) <= al)
    return lo, hi

def agree(pex, k, n):
    lo, hi = cp(k, n, 0.99); return ('AGREE' if lo <= pex <= hi else 'DISAGREE'), (lo, hi)

def regen_params():
    ss = np.random.SeedSequence(C.SEEDS['strata']).spawn(len(C.PRIMARY + C.SECONDARY) + 1)
    out = {}
    for j, s in enumerate(C.PRIMARY):
        rng = np.random.default_rng(ss[j]); ps, Ks, Xs = [], [], []
        for a in range(0, C.NS, C.BATCH):
            p, K, X = C.params(rng, s, min(C.BATCH, C.NS - a)); ps.append(p); Ks.append(K); Xs.append(X)
        out[s] = (np.concatenate(ps), np.concatenate(Ks), np.concatenate(Xs))
    return out

def hyper_tail(N, Kp, n, h):
    return sum(math.comb(Kp, x) * math.comb(N - Kp, n - x) for x in range(h, min(n, Kp) + 1)) / math.comb(N, n)

def binom_tail(n, h, q):
    return sum(math.comb(n, x) * q ** x * (1 - q) ** (n - x) for x in range(h, n + 1))

def perm_null(fam, d0, rng, n):
    """Post-filter null: the 24 seat offsets d0 permuted over the seats (load kept exactly at every w)."""
    out = np.zeros(n)
    for a in range(0, n, 2000):
        b = min(2000, n - a)
        dd = rng.permuted(np.tile(d0, (b, 1)), axis=1)
        ct = np.zeros((b, 97), np.int16); ct[:, fam.pos] = (fam.pt[None, :] + dd) % 26
        out[a:a + b] = fam.score(ct)[0]
    return out

def main(mode):
    smoke = mode == 'smoke'
    t0 = time.time(); summ = {}
    P(f"cycle 262 au262.py {mode}; sha au262 {hashlib.sha256(open(__file__,'rb').read()).hexdigest()[:16]} ex262.c "
      f"{hashlib.sha256(open(os.path.join(HERE,'ex262.c'),'rb').read()).hexdigest()[:16]} fp253 {F.TOOL_SHA[:16]} cn255 {C.TOOL_SHA[:16]}; OMP {OMP}")
    fam = F.Fam(F.POS, F.a2i(F.CRIB))
    if smoke:  # stand-in text: one Vigenere A-Z cipher draw (never K4)
        rng = np.random.default_rng(SEEDS['smoke']); p, K, X = C.params(rng, 'S1', 1)
        ct0 = rng.integers(0, 26, 97); ct0[C.POS] = C.encrypt('S1', p, K, X, C.POS, C.PT[None, :])[0]
    else:
        ct0 = F.a2i(F.K4).astype(np.int64)
    TK = float(fam.score(ct0[None, :].astype(np.int16))[0][0])
    d0 = (ct0[F.POS] - F.a2i(F.CRIB)) % 26
    load = [int(np.sum(np.minimum(d0, 26 - d0) <= w)) for w in F.WS]
    P(f"{'stand-in' if smoke else 'K4'} T1 {TK:.9f}; load w0..3 {load}")
    summ['TK'] = TK; summ['load'] = load
    # ---- gate G-DP: DP / enumeration agree with each other on small periods, every form
    kwr = np.random.default_rng(SEEDS['kw']); KWS = []
    for i in range(3):
        L = int(kwr.integers(5, 11)); W = kwr.integers(0, 26, 10); KWS.append(C.kw_alphabet(W[:L].tolist()))
    P("fixed keyword alphabets (209902):", [''.join(chr(65 + c) for c in X) for X in KWS])
    summ['kw_alphabets'] = [''.join(chr(65 + c) for c in X) for X in KWS]
    gdp = True
    for form, X in [('vig', AZ), ('beau', AZ), ('q3', KAX), ('q3', KWS[0]), ('q1', KWS[1]), ('q2', KWS[2])]:
        for p in (2, 3):
            a = ex('exact', form, p, X, TK); b = ex('brute', form, p, X, TK)
            ok = (a['ge'], a['l11'], a['gel11']) == (b['ge'], b['l11'], b['gel11']); gdp &= ok
    P(f"gate G-DP (DP == enumeration, 6 form/alphabet pairs x p 2,3): {'PASS' if gdp else 'FAIL'}")
    # gate G-T1: C statistic == fp253 on 2,000 random cipher texts of every form (fresh keys, seed smoke stream)
    rng = np.random.default_rng(SEEDS['smoke']); gt = True; mx = 0.0
    for s in C.PRIMARY:
        p, K, X = C.params(rng, s, 300 if smoke else 2000)
        ct = np.zeros((len(p), 97), np.int64); ct[:, C.POS] = C.encrypt(s, p, K, X, C.POS, np.tile(C.PT, (len(p), 1)))
        Tf = fam.score(ct.astype(np.int16))[0]; Tc, Lc = cscore(FORMS[s], list(zip(p, X, K)))
        mx = max(mx, float(np.max(np.abs(Tf - Tc)))); gt &= bool(np.all(np.abs(Tf - Tc) < 1e-9)) and bool(np.all(Lc == C.hall(ct)[:, 2]))
    P(f"gate G-T1 (C T1 == fp253 T1 and C load == cn255 load on {'300' if smoke else '2,000'} draws per stratum S1-S6): max |dT| {mx:.2e} -> {'PASS' if gt else 'FAIL'}")
    summ['gates'] = dict(G_DP=gdp, G_T1=gt, G_T1_maxdiff=mx)
    # ---- gate R: independent recount of case 240's stored null
    reg = regen_params(); st = np.load(NULL255); rok = True; rec = {}
    sha = hashlib.sha256(open(NULL255, 'rb').read()).hexdigest()
    for s in C.PRIMARY:
        p, K, X = reg[s]; n = 2000 if smoke else len(p)
        Tc, Lc = cscore(FORMS[s], list(zip(p[:n], X[:n], K[:n])))
        Ts = st[s][:n, 0].astype(np.float64); Hs = st[s][:n, 3].astype(int)
        dmax = float(np.max(np.abs(Tc - Ts))); lok = bool(np.all(Lc == Hs)); k_c = int(np.sum(Tc >= TK - 1e-9)); k_s = int(np.sum(Ts >= TK - 1e-6))
        ok = dmax < 1e-4 and lok; rok &= ok; rec[s] = dict(n=n, dmax=dmax, load_ok=lok, k_c=k_c, k_stored=k_s)
        P(f"gate R {s}: {n} stored replicates rescored by ex262.c: max |dT| {dmax:.2e} (float32 store), load identical {lok}; k(T1>=TK) C {k_c} stored {k_s} -> {'PASS' if ok else 'FAIL'}")
    P(f"gate R (null255.npz sha {sha[:16]}): {'PASS' if rok else 'FAIL'}"); summ['gate_R'] = dict(passed=rok, sha=sha, per=rec)
    # ---- A1: S1 exact over the full stratum (p uniform 5..10)
    A = {}
    pS1, KS1, XS1 = reg['S1']; TS1 = st['S1'][:, 0].astype(np.float64); HS1 = st['S1'][:, 3].astype(int)
    per = {}; plist = range(5, 11)
    for p in plist:
        e = ex('exact', 'vig', p, AZ, TK); sel = pS1 == p; k = int(np.sum(TS1[sel] >= TK - 1e-6)); n = int(sel.sum())
        lab, ci = agree(e['P_ge'], k, n); per[p] = dict(exact=e, mc_k=k, mc_n=n, label=lab, cp99=ci)
        P(f"A1 S1 VIG-AZ p {p}: exact P(T1>=TK) {e['P_ge']:.6f} (states {e['states']}, {e['sec']} s); case 240 MC {k}/{n} = {k/n:.4f} CP99 {ci[0]:.4f}-{ci[1]:.4f} -> {lab}; "
          f"exact P(load>=11) {e['P_l11']:.5f}, P(T1>=TK | load>=11) {e['P_ge_given_l11']:.4f}")
    pex = float(np.mean([per[p]['exact']['P_ge'] for p in plist])); k = int(np.sum(TS1 >= TK - 1e-6)); n = len(TS1)
    lab, ci = agree(pex, k, n)
    pl = float(np.mean([per[p]['exact']['P_l11'] for p in plist])); pgl = float(np.mean([per[p]['exact']['P_ge'] * 0 + per[p]['exact']['P_ge_given_l11'] * per[p]['exact']['P_l11'] for p in plist])) / pl
    sel = HS1 >= 11; kc = int(np.sum(TS1[sel] >= TK - 1e-6))
    P(f"A1 S1 full stratum (p 5..10 equal weight): exact {pex:.6f} vs case 240 MC {k}/{n} = {k/n:.5f} CP99 {ci[0]:.5f}-{ci[1]:.5f} -> {lab}; "
      f"exact P(load>=11) {pl:.5f} (MC {sel.mean():.5f}); exact P(T1>=TK | load>=11) {pgl:.4f} (MC {kc}/{int(sel.sum())})")
    A['S1'] = dict(per_p={str(k_): v for k_, v in per.items()}, exact=pex, mc_k=k, mc_n=n, label=lab, cp99=ci, exact_P_l11=pl, exact_P_ge_given_l11=pgl)
    # ---- A2: S2 BEAU-AZ and S3 Q3-KA, p 5 exact (S3 also p 6) vs case 240's replicates with that period
    for s, X, plist2 in (('S2', AZ, (5,)), ('S3', KAX, (5,) if smoke else (5, 6))):
        pS, _, _ = reg[s]; TS = st[s][:, 0].astype(np.float64); HS = st[s][:, 3].astype(int)
        for p in plist2:
            if smoke and p > 5: continue
            e = ex('brute', FORMS[s], p, X, TK); sel = pS == p; k = int(np.sum(TS[sel] >= TK - 1e-6)); n = int(sel.sum())
            lab, ci = agree(e['P_ge'], k, n); sl = sel & (HS >= 11); kl = int(np.sum(TS[sl] >= TK - 1e-6))
            A[f'{s}_p{p}'] = dict(exact=e, mc_k=k, mc_n=n, label=lab, cp99=ci, mc_l11=[kl, int(sl.sum())])
            P(f"A2 {s} {C.NAMES[s]} p {p}: exact {e['P_ge']:.6f} ({e['sec']} s, all {e['total']} keys); case 240 MC {k}/{n} = {k/max(n,1):.4f} CP99 {ci[0]:.4f}-{ci[1]:.4f} -> {lab}; "
              f"exact P(load>=11) {e['P_l11']:.5f}, P(T1>=TK | load>=11) {e['P_ge_given_l11']:.4f} (MC {kl}/{int(sl.sum())})")
    # ---- A3: S4-S6 with 3 fixed keyword alphabets, p 5: exact vs fresh MC through cn255.encrypt + fp253 (case 240's code path)
    ms = np.random.SeedSequence(SEEDS['mc']).spawn(9); NMC = 300 if smoke else 2000; c = 0
    for s in ('S4', 'S5', 'S6'):
        for i, X in enumerate(KWS):
            e = ex('brute', FORMS[s], 5, X, TK)
            rng = np.random.default_rng(ms[c]); c += 1
            K = rng.integers(0, 26, (NMC, 10)); Xa = np.tile(np.array(X), (NMC, 1)); pa = np.full(NMC, 5)
            ct = np.zeros((NMC, 97), np.int64); ct[:, C.POS] = C.encrypt(s, pa, K, Xa, C.POS, np.tile(C.PT, (NMC, 1)))
            T = fam.score(ct.astype(np.int16))[0]; k = int(np.sum(T >= TK - 1e-9)); lab, ci = agree(e['P_ge'], k, NMC)
            A[f'{s}_kw{i}_p5'] = dict(exact=e, mc_k=k, mc_n=NMC, label=lab, cp99=ci)
            P(f"A3 {s} {C.NAMES[s]} kw{i} p 5: exact {e['P_ge']:.6f} ({e['sec']} s); fresh MC {k}/{NMC} = {k/NMC:.4f} CP99 {ci[0]:.4f}-{ci[1]:.4f} -> {lab}; "
              f"exact P(load>=11) {e['P_l11']:.5f}, P(T1>=TK | load>=11) {e['P_ge_given_l11']:.4f}")
    # follow-up (frozen): every DISAGREE cell gets a fresh MC of 20,000 uniform keys at the same period / alphabet, scored by the
    # gate-checked C statistic (seed 209903, spawn index 9 + j); label MC-FLUCTUATION if the fresh MC agrees with the exact value
    # (exact inside its CP99), else DISCREPANCY.
    fs = np.random.SeedSequence(SEEDS['mc']).spawn(9 + len(A)); j = 0
    for name, v in A.items():
        if 'per_p' in v:
            cells = [(f"{name}_p{p}", 'vig', int(p), AZ, w) for p, w in v['per_p'].items()]
        else:
            s_ = name.split('_')[0]; p_ = int(name.split('_p')[-1])
            X_ = AZ if s_ == 'S2' else KAX if s_ == 'S3' else KWS[int(name.split('_kw')[1][0])]
            cells = [(name, FORMS[s_], p_, X_, v)]
        for cname, form, p_, X_, w in cells:
            if w['label'] != 'DISAGREE': continue
            rng = np.random.default_rng(fs[9 + j]); j += 1; NF = 2000 if smoke else 20000
            K = rng.integers(0, 26, (NF, 10)); T, _ = cscore(form, [(p_, X_, K[i]) for i in range(NF)])
            kf = int(np.sum(T >= TK - 1e-9)); lab, ci = agree(w['exact']['P_ge'], kf, NF)
            w['followup'] = dict(k=kf, n=NF, cp99=ci, label='MC-FLUCTUATION' if lab == 'AGREE' else 'DISCREPANCY')
            P(f"follow-up {cname}: fresh MC {kf}/{NF} = {kf/NF:.5f} CP99 {ci[0]:.5f}-{ci[1]:.5f} vs exact {w['exact']['P_ge']:.6f} -> {w['followup']['label']}")
    labs = [v['label'] for v in A.values()]
    labs_p = [w['label'] for w in A['S1']['per_p'].values()]
    P(f"A1 per-period cells: {labs_p.count('AGREE')} AGREE / {labs_p.count('DISAGREE')} DISAGREE of {len(labs_p)} (CP99 per cell: about 1 % of cells disagree by chance)")
    P(f"A summary: {labs.count('AGREE')} AGREE / {labs.count('DISAGREE')} DISAGREE of {len(labs)} cells")
    summ['A'] = A
    # ---- B: case 238 against the post-filter (load-preserving) null
    B = {}
    n10 = 10; h_obs = 9; q2 = 5 / 26; L2 = load[2]
    hcrit = next(h for h in range(n10 + 1) if binom_tail(n10, h, q2) <= 0.05)
    size_F0 = hyper_tail(24, L2, n10, hcrit); pF0_hyp = hyper_tail(24, L2, n10, h_obs); pF0_bin = binom_tail(n10, h_obs, q2)
    P(f"B1 F0 (KRYPTOS, w 2, n 10): binomial tail of h {h_obs} = {pF0_bin:.3e} (case 238's 'exact' cell); post-filter hypergeometric (24 seats, load {L2}) = {pF0_hyp:.5f}; "
      f"nominal alpha 0.05 test rejects at h >= {hcrit}: exact size under the load-preserving null {size_F0:.4f} -> G-SIZE {'FAIL' if size_F0 > 0.05 else 'PASS'}")
    B['F0'] = dict(binom=pF0_bin, hyper=pF0_hyp, hcrit=hcrit, size=size_F0)
    NP = 2000 if smoke else 20000
    D = perm_null(fam, d0, np.random.default_rng(SEEDS['perm']), NP)
    pk = (1 + int(np.sum(D >= TK - 1e-9))) / (NP + 1)
    thr = 3.92  # case 238 N1 null 95 % (published)
    fpr = float(np.mean(D >= thr)); lo, hi = cp(int(np.sum(D >= thr)), NP, 0.95)
    # nominal per-cell binomial: share of permutations whose best cell has binomial tail <= 0.05 (T1 >= -log10 0.05)
    fc = float(np.mean(D >= -math.log10(0.05)))
    P(f"B2 post-filter null ({NP} permutations of K4's 24 seat offsets, 209904): K4 T1 p {pk:.4f}; null median {np.median(D):.3f} q95 {np.quantile(D,.95):.3f}; "
      f"G-SIZE of case 238's family decision (T1 >= 3.92, its N1 q95) {fpr:.4f} CP95 {lo:.4f}-{hi:.4f} -> {'FAIL' if lo > 0.05 else 'PASS'}; share with best binomial cell <= 0.05: {fc:.4f}")
    B['perm'] = dict(N=NP, p=pk, median=float(np.median(D)), q95=float(np.quantile(D, .95)), size_family=fpr, size_cp95=[lo, hi], share_cell05=fc)
    # controls: plants keep the load (11 small offsets at w 2: K4's own offset multiset) but put every small offset on a random
    # letter set with n_S == load; each plant against 1,000 permutations of its own offsets. Negatives: fresh permutations of K4.
    rng = np.random.default_rng(SEEDS['plants']); NPL = 5 if smoke else 20; NPN = 300 if smoke else 1000
    small = np.minimum(d0, 26 - d0) <= 2; sm = d0[small]; lg = d0[~small]
    cand = [j for j in range(len(fam.masks)) if fam.nS[j] == L2]; det = 0
    for i in range(NPL):
        m = int(fam.masks[cand[rng.integers(len(cand))]]); inS = np.array([(m >> fam.letters.index(c)) & 1 for c in fam.pt.tolist()], bool)
        dd = np.zeros(24, np.int64); dd[inS] = rng.permutation(sm); dd[~inS] = rng.permutation(lg)
        ct = np.zeros((1, 97), np.int16); ct[0, fam.pos] = (fam.pt + dd) % 26; Tp = float(fam.score(ct)[0][0])
        Dp = perm_null(fam, dd, rng, NPN); pp = (1 + int(np.sum(Dp >= Tp - 1e-9))) / (NPN + 1); det += pp <= 0.05
    rngn = np.random.default_rng(SEEDS['neg']); fl = 0; Ds = np.sort(D)
    for i in range(NPL):
        dd = rngn.permutation(d0); ct = np.zeros((1, 97), np.int16); ct[0, fam.pos] = (fam.pt + dd) % 26; Tn = float(fam.score(ct)[0][0])
        pn = (1 + int(NP - np.searchsorted(Ds, Tn - 1e-9))) / (NP + 1); fl += pn <= 0.05
    gp = det >= math.ceil(0.9 * NPL); gn = fl <= (2 if smoke else 3)
    P(f"B controls: positives (load {L2} concentrated on a letter set with n_S {L2}) {det}/{NPL} at p <= 0.05 -> {'PASS' if gp else 'FAIL'}; "
      f"negatives (fresh permutations of K4's offsets) {fl}/{NPL} flagged -> {'PASS' if gn else 'FAIL'}")
    B['controls'] = dict(pos=det, neg=fl, n=NPL, pos_pass=gp, neg_pass=gn)
    summ['B'] = B
    P(f"wall {time.time()-t0:.1f} s")
    if not smoke:
        open('run262.log', 'w').write('\n'.join(LOG) + '\n')
        json.dump(summ, open('summary262.json', 'w'), indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o))
    else:
        json.dumps(summ, default=lambda o: o.item() if hasattr(o, 'item') else str(o))  # I-493: smoke exercises the summary writer

if __name__ == '__main__':
    main(sys.argv[1])
