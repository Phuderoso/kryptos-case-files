#!/usr/bin/env python3
"""Cycle 253 (case 238, PREREG253): look-elsewhere audit of the "KRYPTOS letters encrypt to within +-2" claim (I-450).

Offset at a crib seat i: d_i = (CT_i - PT_i) mod 26, written in -13..12 (A=0). Seat "small" at window w if |d_i| <= w.
Families (letter sets S drawn from the 13 distinct crib plaintext letters; a set covers every crib seat whose PT letter is in S):
  F1 every subset S with n_S >= 5 seats, w in {0,1,2,3};
  F2 frozen house-keyword letter sets (KW below, S = keyword letters inside the crib letters, n_S >= 5), w in {0,1,2,3};
  F0 the claim as posed: S = KRYPTOS, w = 2, statistic h (count of small seats), no look-elsewhere.
Cell score: exact binomial upper tail P(X >= h_S | n_S, (2w+1)/26); family statistic T = max over cells of -log10(tail).
Nulls: N1 shuffled K4 ciphertext (all 97 letters permuted); N2 crib plaintext letters permuted over the 24 seats (CT fixed).
p_fw = (1 + #{null T >= K4 T}) / (N + 1).
Usage: fp253.py smoke SEED N | fp253.py run   (run writes the registered outputs in the current directory)."""
import hashlib, itertools, json, math, sys, time
import numpy as np

K4 = "OBKRUOXOGHULBSOLIFBBWFLRVQQPRNGKSSOTWTQSJQSSEKZZWATJKLUDIAWINFBNYPVTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR"
POS = list(range(21, 34)) + list(range(63, 74))
CRIB = "EASTNORTHEAST" + "BERLINCLOCK"
WS = (0, 1, 2, 3)
NMIN = 5
KW = ["KRYPTOS", "PALIMPSEST", "ABSCISSA", "BERLIN", "CLOCK", "BERLINCLOCK", "EASTNORTHEAST", "NORTHEAST", "SHADOW",
      "LUCID", "MEMORY", "IQLUSION", "UNDERGRUUND", "DESPARATLY", "LANGLEY", "SANBORN", "SCHEIDT", "WEBSTER",
      "VIRGINIA", "CARTER", "TUTANKHAMUN", "EGYPT", "MAGNETIC", "INVISIBLE", "LAYER", "WHATSTHEPOINT"]
SEEDS = dict(plants=209844, n1=209845, n2=209846, power=209847, smoke=209848)
N1 = 100000; N2 = 100000; NLOO = 10000; NPOW = 1000; QS = (0.5, 0.7, 0.9, 1.0); NOWN = 2000
B = 2000
TOOL_SHA = hashlib.sha256(open(__file__, 'rb').read()).hexdigest()


def a2i(s):
    return np.frombuffer(s.encode(), dtype=np.uint8).astype(np.int16) - 65


def logtail_table():
    t = np.full((len(WS), 25, 26), np.nan)
    for wi, w in enumerate(WS):
        p = (2 * w + 1) / 26
        for n in range(25):
            for h in range(n + 1):
                s = sum(math.comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(h, n + 1))
                t[wi, n, h] = -math.log10(s)
    return t


LT = logtail_table()


class Fam:
    """Seats (positions, PT letters) -> subset structures for F1 and F2."""
    def __init__(self, pos, pt):
        self.pos = np.array(pos); self.pt = np.array(pt)
        self.letters = sorted(set(pt.tolist()))
        L = len(self.letters); self.L = L
        li = {c: j for j, c in enumerate(self.letters)}
        self.E = np.zeros((len(pos), L), np.float32)
        for s, c in enumerate(pt.tolist()):
            self.E[s, li[c]] = 1
        cnt = self.E.sum(0)
        masks = np.arange(1, 1 << L)
        M = ((masks[:, None] >> np.arange(L)) & 1).astype(np.float32)
        nS = (M @ cnt).astype(int)
        keep = nS >= NMIN
        self.M = M[keep]; self.nS = nS[keep]; self.masks = masks[keep]
        self.groups = [(n, np.where(self.nS == n)[0]) for n in sorted(set(self.nS.tolist()))]
        kwm = []
        for k in KW:
            m = 0
            for c in set(k):
                v = ord(c) - 65
                if v in li: m |= 1 << li[v]
            if m and int(sum(cnt[j] for j in range(L) if m >> j & 1)) >= NMIN:
                kwm.append((k, m))
        self.kw = kwm
        self.KM = np.array([[(m >> j) & 1 for j in range(L)] for _, m in kwm], np.float32)
        self.KN = (self.KM @ cnt).astype(int) if kwm else np.zeros(0, int)
        km = 0
        for c in "KRYPTOS":
            v = ord(c) - 65
            if v in li: km |= 1 << li[v]
        self.kryptos = np.array([(km >> j) & 1 for j in range(L)], np.float32)

    def score(self, ct, E=None, detail=False):
        """ct: (b, 97) int; E: optional (b, seats, L) per-replicate letter one-hot (N2). Returns T1, T2, h0 arrays."""
        if E is None:
            d = (ct[:, self.pos] - self.pt[None, :]) % 26
        else:
            d = (ct[:, self.pos] - E[1]) % 26
            Eh = E[0]
        d = np.where(d >= 13, d - 26, d)
        b = ct.shape[0]
        T1 = np.full(b, -np.inf); T2 = np.full(b, -np.inf); h0 = None; best = None
        for wi, w in enumerate(WS):
            small = (np.abs(d) <= w).astype(np.float32)
            hl = small @ self.E if E is None else np.einsum('bs,bsl->bl', small, Eh)
            H = (hl @ self.M.T).astype(int)
            for n, idx in self.groups:
                mh = H[:, idx].max(1)
                v = LT[wi, n, mh]
                if detail:
                    for r in range(b):
                        if v[r] > T1[r]:
                            j = idx[np.argmax(H[r, idx])]
                            best = (w, int(self.masks[j]), n, int(H[r, j]), float(v[r]))
                T1 = np.maximum(T1, v)
            if len(self.kw):
                HK = (hl @ self.KM.T).astype(int)
                v2 = LT[wi, self.KN[None, :], HK].max(1)
                T2 = np.maximum(T2, v2)
            if w == 2:
                h0 = (hl @ self.kryptos).astype(int)
        return (T1, T2, h0, best) if detail else (T1, T2, h0)

    def mask_letters(self, m):
        return ''.join(chr(65 + self.letters[j]) for j in range(self.L) if m >> j & 1)


def null_dist(fam, rng, n, mode, ct0):
    out = np.zeros((n, 3))
    for s in range(0, n, B):
        b = min(B, n - s)
        if mode == 'N1':
            ct = rng.permuted(np.tile(ct0, (b, 1)), axis=1)
            T1, T2, h0 = fam.score(ct)
        else:
            perm = np.argsort(rng.random((b, len(fam.pos))), axis=1)
            ptp = fam.pt[perm]
            Eh = fam.E[perm]
            T1, T2, h0 = fam.score(np.tile(ct0, (b, 1)), E=(Eh, ptp))
        out[s:s + b] = np.c_[T1, T2, h0]
    return out


def pfw(x, dist):
    return (1 + int(np.sum(dist >= x - 1e-12))) / (len(dist) + 1)


def brute(ct, pos, pt):
    """Independent pure-Python F1 (gate G1)."""
    letters = sorted(set(pt))
    best = -1.0
    for r in range(1, len(letters) + 1):
        for S in itertools.combinations(letters, r):
            seats = [i for i, c in enumerate(pt) if c in S]
            if len(seats) < NMIN: continue
            for w in WS:
                h = 0
                for i in seats:
                    dd = (ct[pos[i]] - pt[i]) % 26
                    dd = dd - 26 if dd >= 13 else dd
                    h += abs(dd) <= w
                p = (2 * w + 1) / 26; n = len(seats)
                t = -math.log10(sum(math.comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(h, n + 1)))
                best = max(best, t)
    return best


def plant(rng, fam, ct0, q, nsel=10):
    """Replace the 24 crib-seat CT letters: seats whose PT letter is in a random letter set L* (n_S == nsel) get an
    offset uniform in [-2, 2] with prob q, else uniform over the other 21 offsets; other seats uniform over 26."""
    cand = [j for j in range(len(fam.masks)) if fam.nS[j] == nsel]
    j = cand[rng.integers(len(cand))]; m = int(fam.masks[j])
    inS = {fam.letters[k] for k in range(fam.L) if m >> k & 1}
    ct = ct0.copy()
    for s, (p, c) in enumerate(zip(fam.pos, fam.pt)):
        if c in inS and rng.random() < q:
            o = int(rng.integers(-2, 3))
        elif c in inS:
            o = int(rng.choice([x for x in range(-13, 13) if abs(x) > 2]))
        else:
            o = int(rng.integers(-13, 13))
        ct[p] = (c + o) % 26
    return ct, fam.mask_letters(m)


def stamp(f, scope, text):
    f.write(f"# scope: {scope}\n# text: {text}\n# input_sha256: {hashlib.sha256(K4.encode()).hexdigest()}\n# tool_sha256: {TOOL_SHA}\n")


def main():
    pt = a2i(CRIB); ct0 = a2i(K4)
    assert len(K4) == 97 and len(POS) == 24
    fam = Fam(POS, pt)
    if sys.argv[1] == 'smoke':
        rng = np.random.default_rng(int(sys.argv[2])); n = int(sys.argv[3])
        txt = rng.integers(0, 26, 97).astype(np.int16)
        t = time.time(); d = null_dist(fam, rng, n, 'N1', txt); t1 = time.time() - t
        t = time.time(); d2 = null_dist(fam, rng, n, 'N2', txt); t2 = time.time() - t
        a = fam.score(txt[None, :], detail=True); bt = brute(txt.tolist(), POS, pt.tolist())
        print(f"smoke self-test (random text, not K4): vectorised T1 {a[0][0]:.6f} brute {bt:.6f}")
        print(f"smoke seed {sys.argv[2]} random text, N {n}: N1 {t1:.1f} s, N2 {t2:.1f} s; F1 subsets {len(fam.masks)}, F2 sets {len(fam.kw)}")
        return
    t00 = time.time(); log = open('run253.log', 'w'); stamp(log, 'cycle 253 full run', 'K4 (97 letters)')
    def P(*a):
        s = ' '.join(str(x) for x in a); print(s); log.write(s + '\n'); log.flush()
    P(f"F1 cells: {len(fam.masks)} letter sets x {len(WS)} windows; F2 sets: {[k for k, _ in fam.kw]}")
    # G0 recount
    d = (ct0[POS] - pt) % 26; d = np.where(d >= 13, d - 26, d)
    kr = set(a2i("KRYPTOS").tolist())
    ink = [i for i in range(24) if pt[i] in kr]
    hk = sum(abs(d[i]) <= 2 for i in ink); ho = sum(abs(d[i]) <= 2 for i in range(24) if i not in ink)
    P("offsets:", ' '.join(f"{CRIB[i]}{POS[i]}:{int(d[i]):+d}" for i in range(24)))
    P(f"G0 recount: KRYPTOS seats {len(ink)}, within +-2 {hk}; other seats {24 - len(ink)}, within +-2 {ho}; all {hk + ho}/24")
    T1, T2, h0, best = fam.score(ct0[None, :], detail=True)
    K = dict(T1=float(T1[0]), T2=float(T2[0]), h0=int(h0[0]))
    w, m, n, h, v = best
    P(f"K4: T1 {K['T1']:.4f} (best cell w {w}, set {fam.mask_letters(m)}, n {n}, h {h}); T2 {K['T2']:.4f}; F0 h {K['h0']}")
    # G1 independent brute force
    tb = brute(ct0.tolist(), POS, pt.tolist())
    P(f"G1 brute-force T1 {tb:.6f} vs vectorised {K['T1']:.6f}: {'PASS' if abs(tb - K['T1']) < 1e-9 else 'FAIL'}")
    # nulls
    t = time.time(); r1 = np.random.default_rng(SEEDS['n1']); D1 = null_dist(fam, r1, N1, 'N1', ct0); t1 = time.time() - t
    t = time.time(); r2 = np.random.default_rng(SEEDS['n2']); D2 = null_dist(fam, r2, N2, 'N2', ct0); t2 = time.time() - t
    np.save('null253_N1.npy', D1.astype(np.float32)); np.save('null253_N2.npy', D2.astype(np.float32))
    res = {}
    for nm, D in (('N1', D1), ('N2', D2)):
        res[nm] = dict(F1=pfw(K['T1'], D[:, 0]), F2=pfw(K['T2'], D[:, 1]), F0=(1 + int(np.sum(D[:, 2] >= K['h0']))) / (len(D) + 1),
                       F1_q95=float(np.quantile(D[:, 0], 0.95)), F2_q95=float(np.quantile(D[:, 1], 0.95)))
        P(f"{nm} ({len(D)} reps): p_fw F1 {res[nm]['F1']:.5f} (null 95% {res[nm]['F1_q95']:.3f}), p_fw F2 {res[nm]['F2']:.5f} (null 95% {res[nm]['F2_q95']:.3f}), F0 p (h>={K['h0']}) {res[nm]['F0']:.6f}")
    P(f"null wall: N1 {t1:.1f} s, N2 {t2:.1f} s")
    # plants (gate P)
    rp = np.random.default_rng(SEEDS['plants']); gate = []
    for k in range(20):
        q = 0.9 if k < 10 else None
        if q is None:
            ct = ct0.copy(); ct[POS] = rp.integers(0, 26, 24); Ls = '-'
        else:
            ct, Ls = plant(rp, fam, ct0, q)
        a, b2, c = fam.score(ct[None, :])
        own = null_dist(fam, rp, NOWN, 'N1', ct)
        g = dict(k=k, kind='pos q0.9' if q else 'neg', set=Ls, T1=float(a[0]), p_N1ref=pfw(a[0], D1[:, 0]), p_own=pfw(a[0], own[:, 0]))
        if k in (0, 10):
            g['brute'] = brute(ct.tolist(), POS, pt.tolist()); g['brute_ok'] = abs(g['brute'] - g['T1']) < 1e-9
        gate.append(g)
        P(f"plant {k:2d} {g['kind']:9s} set {Ls:7s} T1 {g['T1']:.3f} p_fw(N1 ref) {g['p_N1ref']:.4f} p_fw(own shuffle {NOWN}) {g['p_own']:.4f}" + (f" brute {'PASS' if g['brute_ok'] else 'FAIL'}" if 'brute' in g else ''))
    pos_hit = sum(g['p_N1ref'] <= 0.05 for g in gate[:10]); neg_hit = sum(g['p_N1ref'] <= 0.05 for g in gate[10:])
    P(f"gate P: positives detected {pos_hit}/10, negatives flagged {neg_hit}/10")
    # power curve
    rw = np.random.default_rng(SEEDS['power']); q95 = res['N1']['F1_q95']; pw = {}
    for q in QS:
        Ts = []
        for _ in range(NPOW):
            ct, _ = plant(rw, fam, ct0, q); Ts.append(ct)
        a, _, _ = fam.score(np.array(Ts))
        pw[q] = float(np.mean([pfw(x, D1[:, 0]) <= 0.05 for x in a]))
        P(f"power F1 (n_S 10, q {q}): {pw[q]:.3f}  ({NPOW} plants, p_fw vs N1 <= 0.05)")
    # leave-one-out (one wrong crib letter / seat): drop seat j, N1 with NLOO reps (seed n1 + j stream via spawn)
    loo = []
    ss = np.random.SeedSequence(SEEDS['n1']).spawn(24)
    for j in range(24):
        keep = [i for i in range(24) if i != j]
        f2 = Fam([POS[i] for i in keep], pt[keep])
        a, b2, c = f2.score(ct0[None, :])
        D = null_dist(f2, np.random.default_rng(ss[j]), NLOO, 'N1', ct0)
        loo.append(dict(seat=f"{CRIB[j]}{POS[j]}", T1=float(a[0]), p=pfw(a[0], D[:, 0])))
        P(f"LOO drop {CRIB[j]}{POS[j]}: T1 {a[0]:.3f} p_fw {loo[-1]['p']:.4f}")
    lmax = max(x['p'] for x in loo); lmin = min(x['p'] for x in loo)
    P(f"LOO p_fw range {lmin:.4f} .. {lmax:.4f}")
    # label
    p1, p2 = res['N1']['F1'], res['N2']['F1']
    if p1 < 0.05 and p2 < 0.05 and lmax < 0.05: lab = 'REPLICATED'
    elif p1 >= 0.05 and pw[0.9] >= 0.5: lab = 'NOT REPLICATED'
    elif p1 >= 0.05: lab = 'LOW-POWER'
    else: lab = 'PROVISIONAL'
    P(f"LABEL (F1, registered rule): {lab}")
    json.dump(dict(K4=K, res=res, gate=gate, power=pw, loo=loo, label=lab, best=dict(w=w, set=fam.mask_letters(m), n=n, h=h),
                   wall_s=time.time() - t00), open('summary253.json', 'w'), indent=1, default=float)
    P(f"wall {time.time() - t00:.1f} s")


if __name__ == '__main__':
    main()
