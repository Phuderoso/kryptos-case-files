"""Cycle 245: summary of Parts S / R / K, gates S-P, R-P, K-P, T; K4 Part S model decrypts (underdetermination demo)."""
import json, random, subprocess, collections, struct
import numpy as np
import tri245 as T
sat = json.load(open('sat245.json')); pl = {r['label']: r for r in json.load(open('plants245.json'))}
nulls = [l.split() for l in open('nulls245.tsv')]
qg = np.fromfile('qg.bin', dtype=np.float32) if False else None
out = []
def P(*a): s = " ".join(str(x) for x in a); print(s); out.append(s)
def nS(lab, o=None): S = sat[lab]['S']; return len(S['0']) + len(S['1']) if o is None else len(S[str(o)])
def nR(lab): return sum(len(v['0']) + len(v['1']) for v in sat[lab]['R'].values())
P("== Part S (two arbitrary cubes), SAT cells of 194 (o0 / o1)")
P("K4", nS('K4', 0), nS('K4', 1), "o0", sat['K4']['S']['0'], "o1", sat['K4']['S']['1'])
nl = [n[0] for n in nulls]
for o in (0, 1, None):
    v = [nS(l, o) for l in nl]; k = nS('K4', o)
    P(f"nulls o{'' if o is None else o}: min {min(v)} median {sorted(v)[12]} max {max(v)} mean {sum(v)/24:.2f}; K4 {k}; rank p (>=) {(1+sum(x>=k for x in v))/25:.3f}, (<=) {(1+sum(x<=k for x in v))/25:.3f}")
cnt = collections.Counter(); 
for l in nl:
    for o in '01':
        for p in sat[l]['S'][o]: cnt[(o, p)] += 1
P("null SAT frequency at K4's SAT cells:", {f"o{o}p{p}": cnt[(o, str(p)) if False else (o, p)] for o in '01' for p in sat['K4']['S'][o]})
P("SAT rate by period band (nulls, both o):", {b: round(sum(cnt[(o, p)] for o in '01' for p in range(lo, hi + 1)) / (24 * 2 * (hi - lo + 1)), 3) for b, (lo, hi) in {'1-10': (1, 10), '11-30': (11, 30), '31-60': (31, 60), '61-97': (61, 97)}.items()})
P("== Part R (single cube, output axis order pi != id), SAT cells of 970")
P("K4", nR('K4'), {pi: (v['0'], v['1']) for pi, v in sat['K4']['R'].items()})
v = [nR(l) for l in nl]; P(f"nulls min {min(v)} median {sorted(v)[12]} max {max(v)}; K4 rank p (>=) {(1+sum(x>=nR('K4') for x in v))/25:.3f}")
P("== Gates")
ok = 0; okd = 0
for k, r in pl.items():
    if r['part'] != 'S': continue
    S = sat[k]['S'][str(r['o'])]; hit = r['p'] in S; ok += hit
    sol, cub = T.solve(T.eqs(r['ct'], r['p'], r['o']), model=True)
    d = T.decode(r['ct'], cub['A'], cub['B'], r['p'], r['o'])
    good = all(d[i] == c for i, c in T.CRIB.items()); okd += good
    P(f"{k} p {r['p']} o {r['o']}: true cell SAT {hit}; model decrypt cribs 24/24 {good}; plant SAT cells {nS(k)} ; model decrypt == pt letters {sum(a==b for a,b in zip(d, r['pt']))}/97")
P(f"gate S-P: true SAT {ok}/10, model-decrypt cribs {okd}/10")
ok = 0
for k, r in pl.items():
    if r['part'] != 'R': continue
    hit = r['p'] in sat[k]['R'][r['pi']][str(r['o'])]; ok += hit
    P(f"{k} pi {r['pi']} p {r['p']} o {r['o']}: true SAT {hit}; R SAT cells {nR(k)}; S SAT cells {nS(k)}")
P(f"gate R-P: {ok}/10")
def kfile(lab, sc):
    L = open(f'outK/{lab}_{sc}.txt').read().split('\n'); H = [l for l in L if l.startswith('H ')]; Tl = [l for l in L if l.startswith('T ')][0]
    return H, Tl
ok = 0; oks = 0
for k, r in pl.items():
    if r['part'] != 'K': continue
    H, Tl = kfile(k, r['scope'])
    want = f"H A {r['ia']} {r['pa']} B {r['ib']} {r['pb']} p {r['p']} o {r['o']} "
    found = any(h.startswith(want) for h in H); ok += found; s_ok = r['p'] in sat[k]['S'][str(r['o'])]; oks += s_ok
    P(f"{k} {r['scope']} A {r['ia']}{r['pa']} B {r['ib']}{r['pb']} p {r['p']} o {r['o']}: recovered {found} (hits in scope {len(H)}); S SAT at true cell {s_ok}")
P(f"gate K-P: recovered {ok}/10, S SAT {oks}/10")
P("== Part K hits")
L = T.lists(); allhits = []
for lab in ['K4'] + nl:
    row = []
    for sc in T.SCOPES:
        H, Tl = kfile(lab, sc); row.append(f"{sc} {len(H)} ({Tl.split('pairs ')[1].split()[0]} pairs, {Tl.split()[2]} cells)")
        for h in H: allhits.append((lab, sc, h))
    P(lab, "; ".join(row))
bug = 0
for lab, sc, h in allhits:
    f = h.split(); p, o = int(f[8]), int(f[10])
    if p not in sat[lab]['S'][str(o)]: bug += 1
    la, lb = T.SCOPES[sc]; A = T.kw_cube(L[la][int(f[2])], f[3]); B = T.kw_cube(L[lb][int(f[5])], f[6])
    ct = T.K4 if lab == 'K4' else dict(nulls)[lab]
    P("HIT", lab, sc, h, T.decode(ct, A, B, p, o))
P("BUG (K hit at a Part S UNSAT cell):", bug)
# gate T: kc245's equality check vs full decrypt-and-compare on random list configs (2,000)
rng = random.Random(245); mism = 0; npos = 0
for i in range(2000):
    sc = rng.choice(list(T.SCOPES)); la, lb = T.SCOPES[sc]
    ia, ib = rng.randrange(len(L[la])), rng.randrange(len(L[lb])); pa, pb = rng.choice('EF'), rng.choice('EF')
    p, o = rng.randint(1, 97), rng.randint(0, 1); A, B = T.kw_cube(L[la][ia], pa), T.kw_cube(L[lb][ib], pb)
    if i % 2 == 0:  # positive case: encrypt an English plant so the check must pass
        pt = T.plaintext(rng); ct = T.make(pt, A, B, p, o)
        if '#' in ct: continue
    else: ct = T.K4
    cA, cB = T.cube_from(A), T.cube_from(B)
    eqv = all((cA if x[0] == 'A' else cB)[x[1]][x[2]] == (cA if y[0] == 'A' else cB)[y[1]][y[2]] for x, y in T.eqs(ct, p, o))
    d = T.decode(ct, A, B, p, o); full = all(d[j] == c for j, c in T.CRIB.items())
    mism += eqv != full; npos += full
P(f"gate T (python eq-check vs decrypt-and-compare): mismatches {mism}, positives {npos}")
# kc245 eq-check vs python on the positive plants: run kc245 on one-row lists
P("== K4 Part S model decrypts (any model; shows cribs fit non-English text)")
for o in '01':
    for p in sat['K4']['S'][o]:
        sol, cub = T.solve(T.eqs(T.K4, p, int(o)), model=True); d = T.decode(T.K4, cub['A'], cub['B'], p, int(o))
        P(f"o{o} p{p} {d}  A={''.join(cub['A'])} B={''.join(cub['B'])}")
open('summary245.txt', 'w').write("\n".join(out) + "\n")
