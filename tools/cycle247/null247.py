"""Cycle 247 T1 (PREREG247; Voynich C135 lesson: an exact 0/N false-positive rate can mean the null layout was drawn
once).  usage: null247.py expect | relaxed SEED OUT.json | sweep REPO
expect : analytic expected number of strict-crib hits of case 232 Part A (ser246.scan) on a text whose carved letters are
         independent uniform: per distinct permutation, order T/S and p, d = number of distinct key classes hit by the 24
         crib seats; P(consistent) = 26^-(24-d) for each of the 12 (alphabet, form) cells.  Prints E and exp(-12 E).
relaxed: the same scan with ONE crib only (R-B: BERLINCLOCK 63-73; R-E: EASTNORTHEAST 21-33), where the analytic
         expectation is >> 1, on K4, the 12 published case-232 nulls (209810) and 12 fresh nulls (SEED).  The registered
         criteria (PREREG247): null texts pairwise distinct anagrams of K4; null counts not all equal; mean null count /
         analytic E in [0.5, 2] for both gates.  Any failure = BUG flag for the case 232 null pipeline.
sweep  : every 97-letter A-Z token in data/cycle2*/ and tools/cycle2*/ files that is an anagram of K4 (but not K4):
         per cycle, number of such tokens, distinct ones, duplicates within the cycle and across cycles."""
import sys, json, random, os, re, collections
from multiprocessing import Pool
import ser246
from ser246 import GRID, SUBS, sigma, ALPH
from kryptos_text import K4
CB = {63 + i: ch for i, ch in enumerate("BERLINCLOCK")}
CE = {21 + i: ch for i, ch in enumerate("EASTNORTHEAST")}
CF = dict(CE); CF.update(CB)

def perms():
    seen = {}
    for g in GRID:
        s = tuple(sigma(*g))
        if s not in seen: seen[s] = g
    return list(seen)

def expect(crib):
    E = 0.0; n = 0
    for s in perms():
        for p in range(1, 25):
            for o in 'TS':
                d = len({((s[i] if o == 'T' else i) % p) for i in crib})
                E += 12 * 26.0 ** -(len(crib) - d); n += 12
    return E, n

def scan_one(args):
    lab, ct, which = args
    crib = CB if which == 'B' else CE
    ser246.CRIB = crib
    h = 0
    for s in perms():
        for sub in SUBS:
            if ser246.consistent(ct, list(s), *sub): h += 1
    return lab, which, h

if __name__ == "__main__":
    c = sys.argv[1]
    if c == 'expect':
        import math
        for name, cr in (('strict', CF), ('R-B', CB), ('R-E', CE)):
            E, n = expect(cr); print(f"{name} cells {n} analytic_E_per_text {E:.6g}" + (f" P(0 hits in 12 nulls) {math.exp(-12*E):.6f} P(0 in 13 texts) {math.exp(-13*E):.6f}" if name == 'strict' else ""))
    elif c == 'relaxed':
        seed = int(sys.argv[2]); cfg = json.load(open('cfgA246.json'))
        old = [tuple(x) for x in cfg['nulls']]
        rng = random.Random(seed); new = []
        for i in range(12):
            l = list(K4); rng.shuffle(l); new.append((f"NF{i:02d}", "".join(l)))
        T = [("K4", K4)] + old + new
        nulls = old + new; srt = sorted(K4)
        chk = dict(distinct=len({t for _, t in nulls}), anagram=sum(sorted(t) == srt for _, t in nulls), equal_K4=sum(t == K4 for _, t in nulls),
                   min_hamming=min(sum(a != b for a, b in zip(x[1], y[1])) for i, x in enumerate(nulls) for y in nulls[i + 1:]))
        jobs = [(l, t, w) for w in 'BE' for l, t in T]
        with Pool(8) as P: res = P.map(scan_one, jobs)
        out = dict(check=chk, counts={f"{w}:{l}": h for l, w, h in res}, nulls_fresh=new)
        for w, cr in (('B', CB), ('E', CE)):
            E, _ = expect(cr); v = [h for l, ww, h in res if ww == w and l != 'K4']
            out[f"gate_{w}"] = dict(E=E, mean=sum(v) / len(v), ratio=sum(v) / len(v) / E, min=min(v), max=max(v), all_equal=len(set(v)) == 1,
                                   K4=[h for l, ww, h in res if ww == w and l == 'K4'][0], old_mean=sum(v[:12]) / 12, fresh_mean=sum(v[12:]) / 12,
                                   PASS=(0.5 <= sum(v) / len(v) / E <= 2.0) and len(set(v)) > 1)
        out['PASS'] = chk['distinct'] == 24 and chk['anagram'] == 24 and chk['equal_K4'] == 0 and out['gate_B']['PASS'] and out['gate_E']['PASS']
        json.dump(out, open(sys.argv[3], 'w'), indent=1)
        print(json.dumps({k: v for k, v in out.items() if k not in ('counts', 'nulls_fresh')}, indent=1))
    elif c == 'sweep':
        repo = sys.argv[2]; srt = sorted(K4); per = collections.defaultdict(list)
        for top in ('data', 'tools'):
            for d in sorted(os.listdir(os.path.join(repo, top))):
                m = re.match(r'cycle(2\d\d)$', d)
                if not m: continue
                for root, _, files in os.walk(os.path.join(repo, top, d)):
                    for f in files:
                        pth = os.path.join(root, f)
                        if f.endswith('.bin'): continue
                        try: txt = open(pth, errors='ignore').read()
                        except Exception: continue
                        for tok in set(re.findall(r'(?<![A-Z])[A-Z]{97}(?![A-Z])', txt)):
                            if tok != K4 and sorted(tok) == srt: per[m.group(1)].append((tok, os.path.relpath(pth, repo)))
        allc = collections.Counter(); owner = collections.defaultdict(set)
        for cyc, L in per.items():
            for tok in {t for t, _ in L}: allc[tok] += 1; owner[tok].add(cyc)
        for cyc in sorted(per):
            toks = {t for t, _ in per[cyc]}; files = sorted({f for _, f in per[cyc]})
            cross = sorted({c for t in toks for c in owner[t] if c != cyc})
            print(f"cycle {cyc} anagram_tokens_distinct {len(toks)} files {len(files)} shared_with_other_cycles {sum(allc[t] > 1 for t in toks)} {('cycles ' + ','.join(cross)) if cross else ''}")
        print("total distinct anagram nulls", len(allc), "appearing in >1 cycle", sum(v > 1 for v in allc.values()))
