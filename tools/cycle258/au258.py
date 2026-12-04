#!/usr/bin/env python3
"""Cycle 258 (case 243, PREREG258, I-470): rerun of case 241 R2 (leave one crib seat out) with a correctly sized negative gate.

Reuses tools/cycle256/au256.py (gen_seats, score, label, plants), tools/cycle255/cn255.py (generators, cp95) and
tools/cycle253/fp253.py (statistic T1, brute force), all unchanged.
Design (frozen in PREREG258):
  null: period 5-10 (window W0), strata S1-S6, 5,000 texts each = two independent blocks of 2,500
        (SeedSequence([209879, b]).spawn(6), b = 0, 1); generated on the 24 seats, rescored per drop;
  full set (24 seats) and each of the 24 drops (23-seat family rebuilt): per-stratum p, pooled p, case 240's rule;
  gates: RT (24 plants, 209882), G1 (vectorised = brute force, full and per drop), P+ (VIG-AZ period 7 keys in Y..C,
         209881: pooled p <= 0.01 in every drop), NEG-D (600 fresh cipher draws, 100 per stratum, 209880, scored as K4 in
         every drop: for every drop the number of draws with pooled p <= 0.05 must be <= the Binomial(600, 0.05)
         quantile at 1 - 0.01/24), NEG-F (the same draws on the full set: count <= Binomial(600, 0.05) 99 % quantile);
  descriptive (registered): S1 CP95 class per drop, block A / B pooled p and the EDGE flag (Voynich K104), tie mass of
  the pooled null at K4's T1, max-influence seat and label without it (Voynich C147), per-draw drop counts.
Usage: au258.py smoke SEED N (never K4) | au258.py run [WORKERS] (writes run258.log, summary258.json in the cwd)."""
import hashlib, json, os, sys, time
from math import comb
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'cycle256'))
import au256 as A
C = A.C; F = A.F
SEEDS = dict(null=209879, neg=209880, pplus=209881, plants=209882, smoke=209883)
NB = 2500; NBLK = 2; NNEG = 100; PPLUS_MAX = 0.01
TOOL_SHA = hashlib.sha256(open(__file__, 'rb').read()).hexdigest()
PRIMARY = A.PRIMARY


def binq(n, p, q):
    """smallest k with P(X <= k) >= q, X ~ Binomial(n, p)."""
    c = 0.0
    for k in range(n + 1):
        c += comb(n, k) * p ** k * (1 - p) ** (n - k)
        if c >= q: return k
    return n


NEG_D_MAX = binq(6 * NNEG, 0.05, 1 - 0.01 / 24)
NEG_F_MAX = binq(6 * NNEG, 0.05, 0.99)
G = {}


def fam_for(j):
    if j is None: return F.Fam(F.POS, C.PT.astype(np.int16))
    return F.Fam(np.delete(np.array(F.POS), j), np.delete(C.PT, j).astype(np.int16))


def one(j):
    """score everything for drop j (None = full 24-seat set)."""
    fd = fam_for(j); ct0 = G['ct0']
    tk = float(fd.score(ct0[None, :])[0][0]); bt = F.brute(ct0.tolist(), list(fd.pos), list(fd.pt.tolist()))
    T = [[A.score(fd, X) for X in blk] for blk in G['NULL']]          # T[b][s]
    tp = float(fd.score(G['ctp'][None, :])[0][0]); tn = fd.score(G['NEG'])[0]
    return dict(j=j, tk=tk, bt=bt, T=T, tp=tp, tn=tn)


def analyse(r):
    tk = r['tk']; N = NB * NBLK
    Ts = [np.concatenate([r['T'][b][s] for b in range(NBLK)]) for s in range(6)]
    ks = [int(np.sum(T >= tk - 1e-9)) for T in Ts]; ps = [(1 + k) / (N + 1) for k in ks]
    pp, pm, lab = A.label(ps, ks, N, True)
    allT = np.sort(np.concatenate(Ts))
    def pool(x): return (1 + (len(allT) - np.searchsorted(allT, x - 1e-9))) / (len(allT) + 1)
    blk = []
    for b in range(NBLK):
        kb = [int(np.sum(r['T'][b][s] >= tk - 1e-9)) for s in range(6)]
        blk.append((1 + sum(kb)) / (1 + 6 * NB))
    edge = (blk[0] <= 0.05) != (blk[1] <= 0.05)
    lo, hi = C.cp95(ks[0] + 1, N + 1)
    s1c = 'above' if lo > 0.05 else ('below' if hi < 0.05 else 'straddles')
    tie = float(np.mean(np.abs(allT - tk) < 1e-9)); above = float(np.mean(allT > tk + 1e-9))
    negp = np.array([pool(x) for x in r['tn']])
    return dict(seat=None if r['j'] is None else int(F.POS[r['j']]), T1=tk, brute=r['bt'], G1=abs(tk - r['bt']) < 1e-9,
                k=ks, p=ps, pooled=pp, pmax=pm, label=lab, S1_cp95=[lo, hi], S1_class=s1c, block_pooled=blk, edge=bool(edge),
                tie_mass=tie, above_mass=above, pplus=pool(r['tp']), neg_p=negp)


def setup():
    A.setwin('W0')
    G['NULL'] = []
    for b in range(NBLK):
        ss = np.random.SeedSequence([SEEDS['null'], b]).spawn(6)
        G['NULL'].append([A.gen_seats(np.random.default_rng(ss[s]), st, NB) for s, st in enumerate(PRIMARY)])
    rp = np.random.default_rng(SEEDS['pplus']); pk = rp.integers(0, 5, 7); ctp = np.zeros(97, np.int64)
    ctp[C.POS] = (C.PT + np.array([24, 25, 0, 1, 2])[pk][C.POS % 7]) % 26; G['ctp'] = ctp
    ns = np.random.SeedSequence(SEEDS['neg']).spawn(6)
    G['NEG'] = np.concatenate([A.gen_seats(np.random.default_rng(ns[s]), st, NNEG) for s, st in enumerate(PRIMARY)])


def main():
    if sys.argv[1] == 'smoke':
        sd = int(sys.argv[2]); n = int(sys.argv[3]); t = time.time()
        global NB
        NB = n; A.setwin('W0'); rng = np.random.default_rng(sd)
        G['NULL'] = [[A.gen_seats(rng, st, n) for st in PRIMARY] for _ in range(NBLK)]
        G['ctp'] = np.zeros(97, np.int64); G['ctp'][C.POS] = C.PT
        G['NEG'] = np.concatenate([A.gen_seats(rng, st, NNEG) for st in PRIMARY])
        G['ct0'] = A.gen_seats(rng, 'S1', 1)[0]          # a cipher draw stands in for K4: never K4 in smoke
        for j in [None, 0, 23]: analyse(one(j))
        print(f"smoke seed {sd} (never K4; no quantiles printed): 3 families x (2 x 6 x {n} + {6 * NNEG} NEG) in {time.time() - t:.1f} s; "
              f"NEG_D_MAX {NEG_D_MAX}, NEG_F_MAX {NEG_F_MAX}")
        return
    W = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    t00 = time.time(); log = open('run258.log', 'w')
    log.write(f"# scope: cycle 258 registered run (PREREG258, I-470)\n# text: K4 (97 letters) vs cipher-generated nulls\n"
              f"# input_sha256: {hashlib.sha256(F.K4.encode()).hexdigest()}\n# tool_sha256: {TOOL_SHA}\n"
              f"# au256_sha256: {A.TOOL_SHA}\n# cn255_sha256: {C.TOOL_SHA}\n# fp253_sha256: {F.TOOL_SHA}\n")
    def P(*a):
        s = ' '.join(str(x) for x in a); print(s, flush=True); log.write(s + '\n'); log.flush()
    out = dict(seeds=SEEDS, NEG_D_MAX=NEG_D_MAX, NEG_F_MAX=NEG_F_MAX)
    ok, rows = A.plants(fam_for(None), np.random.default_rng(SEEDS['plants']), P)
    out['gate_RT'] = dict(passed=ok, n=24, rows=rows); P(f"gate RT: {ok}/24 (PASS iff 24/24)")
    G['ct0'] = F.a2i(F.K4).astype(np.int64)
    t = time.time(); setup(); P(f"null 2 blocks x 6 strata x {NB} + NEG {len(G['NEG'])} generated [{time.time() - t:.1f} s]")
    import multiprocessing as mp
    jobs = [None] + list(range(24))
    with mp.get_context('fork').Pool(W) as pool:
        res = pool.map(one, jobs, chunksize=1)
    R = [analyse(r) for r in res]; full = R[0]; drops = R[1:]
    P(f"full 24 seats: T1 {full['T1']:.6f} brute {'=' if full['G1'] else '!='}; p S1..S6 {' '.join(f'{x:.4f}' for x in full['p'])}; "
      f"pooled {full['pooled']:.5f} -> {full['label']}; S1 CP95 [{full['S1_cp95'][0]:.4f}, {full['S1_cp95'][1]:.4f}] {full['S1_class']}; "
      f"blocks {full['block_pooled'][0]:.5f}/{full['block_pooled'][1]:.5f}; tie mass {full['tie_mass']:.4f}, above {full['above_mass']:.4f}")
    for d, j in zip(drops, range(24)):
        hl = int(np.sum(np.abs(((G['ct0'][np.delete(C.POS, j)] - np.delete(C.PT, j)) % 26 + 13) % 26 - 13) <= 2)); d['load_w2'] = hl
        P(f"drop seat {d['seat']:2d} ({chr(65 + int(C.PT[j]))}/{F.K4[d['seat']]}): T1 {d['T1']:.6f} brute {'=' if d['G1'] else '!='}, load {hl}/23; "
          f"p S1..S6 {' '.join(f'{x:.4f}' for x in d['p'])}; pooled {d['pooled']:.5f} -> {d['label']}; S1 CP95 [{d['S1_cp95'][0]:.4f}, {d['S1_cp95'][1]:.4f}] {d['S1_class']}; "
          f"blocks {d['block_pooled'][0]:.5f}/{d['block_pooled'][1]:.5f}{' EDGE' if d['edge'] else ''}; tie {d['tie_mass']:.4f}; P+ {d['pplus']:.6f}")
    g1 = full['G1'] and all(d['G1'] for d in drops)
    pplus_ok = all(d['pplus'] <= PPLUS_MAX for d in drops)
    negD = [int(np.sum(d['neg_p'] <= 0.05)) for d in drops]; negF = int(np.sum(full['neg_p'] <= 0.05))
    negD_ok = max(negD) <= NEG_D_MAX; negF_ok = negF <= NEG_F_MAX
    M = np.array([d['neg_p'] for d in drops]).T <= 0.05; cnt = M.sum(1)
    P(f"gate G1 (full + 24 drops): {'PASS' if g1 else 'FAIL'}; gate P+ (pooled <= {PPLUS_MAX} in all 24 drops): {'PASS' if pplus_ok else 'FAIL'} "
      f"(max {max(d['pplus'] for d in drops):.6f})")
    P(f"gate NEG-D ({len(G['NEG'])} draws; per drop count with pooled p <= 0.05, max over drops <= {NEG_D_MAX}): counts {negD} max {max(negD)} -> {'PASS' if negD_ok else 'FAIL'}")
    P(f"gate NEG-F (full set count <= {NEG_F_MAX}): {negF} -> {'PASS' if negF_ok else 'FAIL'}")
    P(f"NEG per draw (descriptive): draws with >= 1 drop flagged {int(np.sum(cnt >= 1))}, >= 12 drops {int(np.sum(cnt >= 12))}, all 24 {int(np.sum(cnt == 24))} "
      f"of {len(cnt)}; histogram {np.bincount(cnt, minlength=25).tolist()}")
    trusted = ok == 24 and g1 and pplus_ok and negD_ok and negF_ok
    frag = [d['seat'] for d in drops if d['pooled'] >= 0.05]
    summ = 'INSUFFICIENT-DISCRIMINATION' if not trusted else ('SEAT-FRAGILE' if frag else 'SEAT-ROBUST')
    labs = {}; s1 = {}
    for d in drops: labs[d['label']] = labs.get(d['label'], 0) + 1; s1[d['S1_class']] = s1.get(d['S1_class'], 0) + 1
    infl = max(drops, key=lambda d: abs(np.log10(d['pooled'] / full['pooled'])))
    P(f"R2' pooled p range {min(d['pooled'] for d in drops):.5f}-{max(d['pooled'] for d in drops):.5f}; seats with pooled >= 0.05: {frag}")
    P(f"R2' per-drop labels (N {NB * NBLK}/stratum): {labs}; S1 CP95 classes {s1}; EDGE drops {[d['seat'] for d in drops if d['edge']]}")
    P(f"max influence (C147 form): seat {infl['seat']}, pooled {full['pooled']:.5f} -> {infl['pooled']:.5f} (factor {infl['pooled'] / full['pooled']:.3f}), label without it {infl['label']}")
    P(f"R2' summary (frozen): {summ}")
    for d in R: d['neg_p'] = None
    out.update(full=full, drops=drops, gate_G1=g1, gate_PPLUS=pplus_ok, gate_NEG_D=dict(counts=negD, max=max(negD), bound=NEG_D_MAX, passed=negD_ok),
               gate_NEG_F=dict(count=negF, bound=NEG_F_MAX, passed=negF_ok), neg_per_draw_hist=np.bincount(cnt, minlength=25).tolist(),
               fragile_seats=frag, label_counts=labs, S1_classes=s1, max_influence=dict(seat=infl['seat'], pooled=infl['pooled'], label=infl['label']),
               summary=summ, wall_s=time.time() - t00, tool_sha256=TOOL_SHA, au256_sha256=A.TOOL_SHA, cn255_sha256=C.TOOL_SHA, fp253_sha256=F.TOOL_SHA)
    json.dump(out, open('summary258.json', 'w'), indent=1, default=float)
    P(f"wall {time.time() - t00:.1f} s")


if __name__ == '__main__':
    main()
