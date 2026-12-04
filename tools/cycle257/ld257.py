#!/usr/bin/env python3
"""Cycle 257 (case 242, PREREG257, I-462 + I-471): what makes the crib-seat load? Near-identity (sparse) keys.

Model family NI(alph, w): K4 = substitution on tableau alph (A-Z or KRYPTOS-keyed KA) with key k_i, c = X[(Xi[p] + k_i) mod 26]
(Vigenere / Quagmire III form; variant = -k, same window), where the key is *near identity*: |k_i| <= w at most positions.
Offset at a crib seat: d = (Xi[CT at the seat's carved position] - Xi[PT]) mod 26, signed -13..12; seat "near" iff |d| <= w.
  Part A (exact): optional transposition frame S from the house bank (perms97.bin, 165,065 rows) and its inverses + identity;
    PT position i is carved at S[i]. The key may run in PT or carved order: d is the same, so one count covers both layer
    orders. Load(S) = #near seats. If K4's max load over all frames is M, every NI key with at most 23 - M exceptions on the
    24 crib seats is impossible behind every frame (EXACT-EXCL within the model).
  Part B (statistical, direct): sparse key, k_i uniform on [-w, w] with probability q, uniform on Z26 otherwise; plaintext an
    English trigram chain (trigrams marginalised from data/support/quadgrams.json). Statistic S = ln P(CT at the 73 non-crib
    seats | model, PT clamped to the cribs) - 73 ln(1/26), forward algorithm. Nulls N0 (iid uniform letters at the 73 seats =
    the exact q = 0 null) and N1 (K4's 73 non-crib letters shuffled among themselves).
  Part C (descriptive): C1 residue-class coverage of the near seats mod p (p 2-26) vs shuffled K4; C2 period ladder of case
    238's T1 and the load under the case 240 strata S1-S3 at single periods 1-26 (cn255.py / fp253.py imported unchanged).
Usage: ld257.py smoke SEED   (gates and plants only; K4 is never scored)
       ld257.py run          (registered run; writes run257.log, summary257.json in the cwd)"""
import hashlib, json, math, os, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'cycle253')); sys.path.insert(0, os.path.join(HERE, '..', 'cycle255'))
import fp253 as F
import cn255 as C

K4 = F.K4; POS = np.array(F.POS); PTC = F.a2i(F.CRIB).astype(np.int64)
NONCRIB = np.array([i for i in range(97) if i not in set(F.POS)])
KA = "KRYPTOSABCDEFGHIJLMNQUVWXZ"
ALPH = dict(AZ=np.arange(26), KA=np.array([ord(c) - 65 for c in KA]))
BANK = "/home/box/kryptos_support_backup/perms97.bin"; BANK_SHA = "004ffc248d17e1a3fbb918122d580c4a0b2461ab4f4d43f3efbdc2e006e7e862"
QUAD = os.path.join(HERE, '..', '..', 'data', 'support', 'quadgrams.json')
SEEDS = dict(A_plants=209870, A_null=209871, B_N0=209872, B_N1=209873, B_plants=209874, B_plants1=209875,
             C2=209876, C1=209877, smoke=209878)
WS = (0, 1, 2, 3); QS = (0.2, 0.33, 0.5, 0.7, 0.9); WB = 2
NA_NULL = 20; NB0 = 2000; NB1 = 2000; NBP = 200; NC1 = 10000; NC2 = 2000
TOOL_SHA = hashlib.sha256(open(__file__, 'rb').read()).hexdigest()
ENGI = C.ENGI
LOG = None


def P(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True)
    if LOG: LOG.write(s + '\n'); LOG.flush()


def a2i(s): return np.frombuffer(s.encode(), np.uint8).astype(np.int64) - 65


def inv(X):
    Xi = np.empty(26, np.int64); Xi[X] = np.arange(26); return Xi


def signed(d): d = d % 26; return np.where(d >= 13, d - 26, d)


# ---------------- Part A ----------------
def load_frames():
    raw = open(BANK, 'rb').read()
    assert hashlib.sha256(raw).hexdigest() == BANK_SHA, 'bank sha mismatch'
    B = np.frombuffer(raw, np.int16).reshape(-1, 97).astype(np.int64)
    Binv = np.argsort(B, axis=1)
    return np.concatenate([np.arange(97)[None, :], B, Binv]), len(B)


def loads(ct, frames, alph, crib=PTC):
    """ct (97,) ints -> (n_frames, 4) near-seat counts at w 0..3."""
    X = ALPH[alph]; Xi = inv(X)
    cs = ct[frames[:, POS]]                       # (n, 24) carved letters at the seats
    d = np.abs(signed(Xi[cs] - Xi[crib][None, :]))
    return np.stack([(d <= w).sum(1) for w in WS], 1)


def load_scalar(ct, S, alph, w, crib=PTC):
    X = list(ALPH[alph]); n = 0
    for j, i in enumerate(F.POS):
        d = (X.index(int(ct[int(S[i])])) - X.index(int(crib[j]))) % 26
        d = d - 26 if d >= 13 else d
        n += abs(d) <= w
    return n


def ni_encrypt(pt, S, alph, k):
    """PT position i -> carved position S[i], c = X[(Xi[p] + k_i) mod 26]."""
    X = ALPH[alph]; Xi = inv(X); ct = np.zeros(97, np.int64)
    ct[S] = X[(Xi[pt] + k) % 26]
    return ct


def ni_decrypt_scalar(ct, S, alph, k):
    X = list(ALPH[alph]); return [X[(X.index(int(ct[int(S[i])])) - int(k[i])) % 26] for i in range(97)]


def partA_plants(frames, rng, nb):
    rows = []; ok = 0
    for i in range(18):
        one_err = i >= 12
        alph = ['AZ', 'KA'][i % 2]; w = [1, 2, 3][i % 3]; f = int(rng.integers(0, 5))
        fi = 0 if i in (0, 12) else int(rng.integers(1, len(frames)))
        S = frames[fi]
        o = int(rng.integers(0, len(ENGI) - 97)); pt = ENGI[o:o + 97].copy(); pt[POS] = PTC
        if one_err:
            j = int(rng.integers(0, 24)); pt[POS[j]] = (pt[POS[j]] + int(rng.integers(1, 26))) % 26
        k = np.where(rng.random(97) < 0.8, rng.integers(-w, w + 1, 97), rng.integers(0, 26, 97))
        k[POS] = rng.integers(-w, w + 1, 24)
        ex = rng.choice(24, f, replace=False)
        for j in ex:   # exception: key value outside the window
            k[POS[j]] = int(rng.choice([v for v in range(26) if abs(v - 26 if v >= 13 else v) > w]))
        ct = ni_encrypt(pt, S, alph, k)
        rt = ni_decrypt_scalar(ct, S, alph, k) == pt.tolist()
        L = loads(ct, frames, alph)[:, WS.index(w)]
        need = 24 - f - (1 if one_err else 0)
        top = int(L.max()); ties = int((L == top).sum())
        g = rt and L[fi] >= need and top >= need and load_scalar(ct, S, alph, w) == L[fi]   # exactness: a true NI config is never excluded
        ok += g
        rows.append(dict(i=i, one_err=one_err, alph=alph, w=w, f=f, frame=fi, rt=rt, load=int(L[fi]), need=need, top=top,
                         ties=ties, rank1=bool(L[fi] == top), ok=bool(g)))
        P(f"A plant {i:2d} {'1err' if one_err else 'exact'} {alph} w{w} f{f} frame {fi}: RT {'OK' if rt else 'FAIL'}, "
          f"planted load {L[fi]} (need >= {need}), bank max {top} ({ties} frame(s) at max, planted {'at' if L[fi] == top else 'below'} max) -> {'PASS' if g else 'FAIL'}")
    return ok, rows


# ---------------- Part B ----------------
def trigram_lm():
    q = json.load(open(QUAD))['q']
    c3 = np.zeros((26, 26, 26))
    for k, v in q.items():
        a = [ord(x) - 65 for x in k]; c3[a[0], a[1], a[2]] += 10 ** v
    c3 += 1e-9 * c3.sum()
    T = c3 / c3.sum(2, keepdims=True)              # P(z | x, y)
    pi = c3.sum(2); pi /= pi.sum()                  # P(x, y)
    return pi, T


def emis(alph, q, w):
    """E[p, c] = P(c | p) in letter space."""
    Xi = inv(ALPH[alph]); d = np.abs(signed(Xi[None, :] - Xi[:, None]))   # d[p, c]
    return q * (d <= w) / (2 * w + 1) + (1 - q) / 26


def forward(CT, E, pi, T, clamp):
    """CT (b, 97) -> (b,) ln P(CT at non-clamped seats); clamp: dict pos -> letter (state fixed, emission 1)."""
    b = CT.shape[0]
    def em(i):
        if i in clamp:
            v = np.zeros((b, 26)); v[:, clamp[i]] = 1.0; return v
        return E[:, CT[:, i]].T                     # (b, 26) over p
    e0, e1 = em(0), em(1)
    al = pi[None, :, :] * e0[:, :, None] * e1[:, None, :]   # (b, x, y)
    s = al.sum((1, 2)); ll = np.log(s); al /= s[:, None, None]
    Tt = np.ascontiguousarray(T.transpose(1, 0, 2))            # (y, x, z)
    for i in range(2, 97):
        nxt = np.matmul(al.transpose(2, 0, 1), Tt).transpose(1, 0, 2)   # (y,b,x)@(y,x,z)->(y,b,z)->(b,y,z)
        nxt *= em(i)[:, None, :]
        s = nxt.sum((1, 2)); ll += np.log(s); al = nxt / s[:, None, None]
    return ll


def stat(CT, E, pi, T, crib=PTC):
    clamp = {int(p): int(c) for p, c in zip(POS, crib)}
    return forward(CT, E, pi, T, clamp) - len(NONCRIB) * math.log(1 / 26)


def brute_check(E, pi, T, rng):
    """Gate GB: forward = brute-force path sum on a 6-letter text with 3 clamped seats (26^3 free paths)."""
    L = 6; CT = rng.integers(0, 26, (1, L)); clamp = {1: 4, 3: 0, 4: 18}
    free = [i for i in range(L) if i not in clamp]; tot = 0.0
    for a in range(26):
        for b in range(26):
            for c in range(26):
                p = [0] * L; p[free[0]], p[free[1]], p[free[2]] = a, b, c
                for k, v in clamp.items(): p[k] = v
                pr = pi[p[0], p[1]]
                for i in range(2, L): pr *= T[p[i - 2], p[i - 1], p[i]]
                for i in free: pr *= E[p[i], CT[0, i]]
                tot += pr
    # forward on a 6-letter text: reuse code with a length parameter
    b = 1
    def em(i):
        if i in clamp:
            v = np.zeros((b, 26)); v[:, clamp[i]] = 1.0; return v
        return E[:, CT[:, i]].T
    al = pi[None] * em(0)[:, :, None] * em(1)[:, None, :]; ll = math.log(al.sum()); al /= al.sum()
    for i in range(2, L):
        nxt = np.einsum('bxy,xyz->byz', al, T) * em(i)[:, None, :]; s = nxt.sum(); ll += math.log(s); al = nxt / s
    return math.log(tot), ll


def sparse_plants(rng, n, alph, q, w, one_err=False):
    X = ALPH[alph]; Xi = inv(X); out = np.zeros((n, 97), np.int64)
    for r in range(n):
        o = int(rng.integers(0, len(ENGI) - 97)); pt = ENGI[o:o + 97].copy(); pt[POS] = PTC
        if one_err:
            j = int(rng.integers(0, 24)); pt[POS[j]] = (pt[POS[j]] + int(rng.integers(1, 26))) % 26
        k = np.where(rng.random(97) < q, rng.integers(-w, w + 1, 97), rng.integers(0, 26, 97))
        out[r] = X[(Xi[pt] + k) % 26]
    return out


def viterbi(ct, E, pi, T):
    clamp = {int(p): int(c) for p, c in zip(POS, PTC)}
    lE = np.log(E); lT = np.log(T)
    def em(i):
        if i in clamp:
            v = np.full(26, -np.inf); v[clamp[i]] = 0; return v
        return lE[:, ct[i]]
    dl = np.log(pi) + em(0)[:, None] + em(1)[None, :]; bp = []
    for i in range(2, 97):
        cand = dl[:, :, None] + lT                   # (x, y, z)
        a = cand.argmax(0); dl = cand.max(0) + em(i)[None, :]; bp.append(a)
    y, z = np.unravel_index(dl.argmax(), dl.shape); seq = [int(y), int(z)]
    for a in reversed(bp): seq.insert(0, int(a[seq[0], seq[1]]))
    return ''.join(chr(65 + c) for c in seq)


def qscore(s):
    q = json.load(open(QUAD)); fl = q['floor']; q = q['q']
    return sum(q.get(s[i:i + 4], fl) for i in range(len(s) - 3)) / (len(s) - 3)


# ---------------- Part C ----------------
def near_mask(ct, w=2):
    return np.abs(signed(ct[..., POS] - PTC)) <= w


def resid_cover(mask, p):
    """Number of near seats lying in residue classes mod p whose crib seats are all near (mask (..., 24))."""
    r = POS % p; tot = np.zeros(mask.shape[:-1], int)
    for c in np.unique(r):
        idx = np.where(r == c)[0]; allnear = mask[..., idx].all(-1)
        tot += allnear * len(idx)
    return tot


def main():
    global LOG
    mode = sys.argv[1]; t00 = time.time()
    frames, nb = load_frames()
    pi, T = trigram_lm()
    if mode == 'smoke':
        rng = np.random.default_rng(int(sys.argv[2]))
        okA, _ = partA_plants(frames, rng, nb); P(f"smoke A plants {okA}/18")
        lf, lb = brute_check(emis('AZ', 0.33, 2), pi, T, rng); P(f"smoke GB brute {lf:.10f} forward {lb:.10f}")
        t = time.time(); E = emis('AZ', 0.33, 2)
        S0 = stat(rng.integers(0, 26, (2000, 97)), E, pi, T); P(f"smoke B 2000 uniform texts {time.time() - t:.1f} s, mean {S0.mean():.2f}")
        Sp = stat(sparse_plants(rng, 200, 'AZ', 0.33, 2), E, pi, T); P(f"smoke B plants q .33 mean {Sp.mean():.2f}, power vs smoke-N0 95% {np.mean(Sp > np.quantile(S0, .95)):.3f}")
        fam = F.Fam(F.POS, PTC.astype(np.int16)); t = time.time()
        C.PMIN = C.PMAX = 7; Tn, H = C.sample(fam, rng, 'S1', 2000); P(f"smoke C2 2000 draws {time.time() - t:.1f} s")
        P(f"smoke wall {time.time() - t00:.1f} s"); return
    LOG = open('run257.log', 'w'); res = dict(tool_sha=TOOL_SHA, seeds=SEEDS)
    P(f"ld257.py {TOOL_SHA[:16]} run start; frames {len(frames)} (identity + {nb} bank + {nb} inverses)")
    ct4 = a2i(K4)
    # ---- gates
    lf, lb = brute_check(emis('AZ', 0.33, 2), pi, T, np.random.default_rng(SEEDS['smoke']))
    gb = abs(lf - lb) < 1e-9; P(f"GB forward vs brute: {lf:.12f} {lb:.12f} -> {'PASS' if gb else 'FAIL'}")
    okA, rowsA = partA_plants(frames, np.random.default_rng(SEEDS['A_plants']), nb)
    P(f"A plants {okA}/18 -> {'PASS' if okA == 18 else 'FAIL'}")
    res['gates'] = dict(GB=gb, A_plants=okA, A_rows=rowsA)
    # ---- Part A on K4 + nulls
    A = {}
    rngn = np.random.default_rng(SEEDS['A_null']); nulls = [rngn.permutation(ct4) for _ in range(NA_NULL)]
    for alph in ('AZ', 'KA'):
        L = loads(ct4, frames, alph); Ln = np.array([loads(z, frames, alph).max(0) for z in nulls])
        for wi, w in enumerate(WS):
            M = int(L[:, wi].max()); arg = np.where(L[:, wi] == M)[0]
            sc = [load_scalar(ct4, frames[a], alph, w) for a in arg[:50]]
            g = all(s == M for s in sc) and load_scalar(ct4, frames[0], alph, w) == L[0, wi]
            nm = Ln[:, wi]; q95 = float(np.quantile(nm, 0.95)); pn = (1 + int((nm >= M).sum())) / (NA_NULL + 1)
            lab = 'NO-SIGNAL' if M <= nm.max() else 'ABOVE-NULL-RANGE'
            hist = np.bincount(L[:, wi], minlength=25)
            A[f"{alph}_w{w}"] = dict(direct=int(L[0, wi]), max=M, n_at_max=len(arg), frames_at_max=arg[:20].tolist(),
                                     excl_max_exceptions=23 - M, null_max=nm.tolist(), p_null=pn, label_stat=lab, recount=g,
                                     hist=hist.tolist())
            P(f"A {alph} w{w}: direct load {L[0, wi]}, bank max {M} at {len(arg)} frame(s) (recount {'OK' if g else 'FAIL'}); "
              f"nulls max {nm.min()}-{nm.max()} (p {pn:.3f}) -> EXACT-EXCL: NI keys with <= {23 - M} exceptions on the 24 seats; stat {lab}")
    res['A'] = A
    # ---- Part B
    B = {}; rng0 = np.random.default_rng(SEEDS['B_N0']); rng1 = np.random.default_rng(SEEDS['B_N1'])
    N0 = rng0.integers(0, 26, (NB0, 97))
    N1 = np.tile(ct4, (NB1, 1))
    for r in range(NB1): N1[r, NONCRIB] = ct4[NONCRIB][rng1.permutation(len(NONCRIB))]
    rp = np.random.default_rng(SEEDS['B_plants']); rp1 = np.random.default_rng(SEEDS['B_plants1'])
    for alph in ('AZ', 'KA'):
        for q in QS:
            E = emis(alph, q, WB); key = f"{alph}_q{q}"
            s4 = float(stat(ct4[None, :], E, pi, T)[0]); s0 = stat(N0, E, pi, T); s1 = stat(N1, E, pi, T)
            sp = stat(sparse_plants(rp, NBP, alph, q, WB), E, pi, T)
            sp1 = stat(sparse_plants(rp1, NBP, alph, q, WB, one_err=True), E, pi, T)
            c0 = float(np.quantile(s0, 0.95)); pw = float(np.mean(sp > c0)); pw1 = float(np.mean(sp1 > c0))
            p0 = (1 + int((s0 >= s4).sum())) / (NB0 + 1); p1 = (1 + int((s1 >= s4).sum())) / (NB1 + 1)
            first12 = int((sp[:12] > c0).sum())
            if pw < 0.8: lab = 'INSUFFICIENT-DISCRIMINATION'
            elif p0 >= 0.05 and p1 >= 0.05: lab = 'NO-SIGNAL'
            elif p0 < 0.05 and p1 < 0.05: lab = 'SIGNAL-CANDIDATE'
            else: lab = 'INSUFFICIENT-DISCRIMINATION'
            pn = q + (1 - q) * (2 * WB + 1) / 26; h = int(C.hall(ct4[None, :])[0][2])
            crib_le = sum(math.comb(24, j) * pn ** j * (1 - pn) ** (24 - j) for j in range(h + 1))
            crib_ge = sum(math.comb(24, j) * pn ** j * (1 - pn) ** (24 - j) for j in range(h, 25))
            vt = viterbi(ct4, E, pi, T); vq = qscore(vt)
            B[key] = dict(K4=s4, N0_mean=float(s0.mean()), N0_q95=c0, N1_mean=float(s1.mean()), N1_q95=float(np.quantile(s1, .95)),
                          p_N0=p0, p_N1=p1, power=pw, power_1err=pw1, plants12=first12, plant_median=float(np.median(sp)),
                          label=lab, viterbi=vt, viterbi_q=vq, crib_P_le=crib_le, crib_P_ge=crib_ge)
            P(f"B {key} w{WB}: K4 S {s4:.2f}; N0 mean {s0.mean():.2f} q95 {c0:.2f} (p {p0:.4f}); N1 mean {s1.mean():.2f} (p {p1:.4f}); "
              f"plants median {np.median(sp):.2f}, power {pw:.3f} (first 12: {first12}/12), one-error power {pw1:.3f} -> {lab}; crib seats: P(load <= {h} | q) {crib_le:.2e}, P(load >= {h} | q) {crib_ge:.3f}")
            P(f"   Viterbi (descriptive) {vt}  quadgram/letter {vq:.3f}")
    res['B'] = B
    # ---- Part C1
    rngc = np.random.default_rng(SEEDS['C1']); Z = np.array([rngc.permutation(ct4) for _ in range(NC1)])
    m4 = near_mask(ct4); mz = near_mask(Z); C1 = {}
    P(f"C1 K4 near seats (w 2): {int(m4.sum())} at {POS[m4].tolist()}")
    for p in range(2, 27):
        k4 = int(resid_cover(m4, p)); kz = resid_cover(mz, p)
        C1[p] = dict(K4=k4, null_mean=float(kz.mean()), p=(1 + int((kz >= k4).sum())) / (NC1 + 1))
        P(f"C1 p {p:2d}: near seats in all-near classes {k4:2d} / {int(m4.sum())}; shuffled mean {kz.mean():.2f}, p {C1[p]['p']:.4f}")
    res['C1'] = C1
    # ---- Part C2 (I-471 ladder)
    fam = F.Fam(F.POS, PTC.astype(np.int16)); t4 = float(fam.score(ct4[None, :])[0][0]); h4 = C.hall(ct4[None, :])[0]
    P(f"C2 K4 T1 {t4:.4f}, load w0-3 {h4.tolist()}")
    rng2 = np.random.default_rng(SEEDS['C2']); C2 = {}
    for p in range(1, 27):
        C.PMIN = C.PMAX = p; row = {}
        for s in ('S1', 'S2', 'S3'):
            Tn, H = C.sample(fam, rng2, s, NC2)
            pt_ = (1 + int((Tn >= t4 - 1e-9).sum())) / (NC2 + 1); ld = H[:, 2] >= h4[2]
            pc = (1 + int(((Tn >= t4 - 1e-9) & ld).sum())) / (1 + int(ld.sum()))
            row[s] = dict(pT1=pt_, load_share=float(ld.mean()), p_given_load=pc)
        C2[p] = row
        P(f"C2 period {p:2d}: " + '; '.join(f"{s} {C.NAMES[s]} pT1 {row[s]['pT1']:.4f} load>={h4[2]} {row[s]['load_share']:.4f} p|load {row[s]['p_given_load']:.3f}" for s in row))
    res['C2'] = C2; res['wall_s'] = time.time() - t00
    json.dump(res, open('summary257.json', 'w'), indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o))
    P(f"wall {time.time() - t00:.1f} s")


if __name__ == '__main__':
    main()
