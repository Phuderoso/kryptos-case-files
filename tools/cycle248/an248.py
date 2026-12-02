"""Cycle 248 analysis: gate P, per-band counts K4 vs nulls, K4 hit decrypts + quadgram scores."""
import json, collections, numpy as np, statistics as st
from gen248 import ALPH, CRIB, AZ
from kryptos_text import K4
P = np.fromfile('perms248.bin', dtype='<i2').reshape(-1, 97); QG = np.fromfile('qg.bin', dtype='<f4')
lab = {int(l.split('\t')[0]): l.split('\t')[2].strip() for l in open('perms248.tsv')}
T = dict(l.rstrip('\n').split('\t') for l in open('texts248.tsv'))
H = collections.defaultdict(list)
for l in open('hits248.tsv'):
    if l.startswith('HIT'):
        _, t, q, a, f, p, o = l.rstrip('\n').split('\t'); H[t].append((int(q), a, f, int(p), o))
plants = json.load(open('plants248.json')); ok = 0
for r in plants:
    a, f, p, o = r['sub']; tru = (r['perm'], a, f, p, o); hit = tru in H[r['label']]; ok += hit
    print("plant", r['label'], "perm", r['perm'], lab[r['perm']][:40], r['sub'], "recovered" if hit else "MISSED")
print("gate P", ok, "/", len(plants))
def band(p, f): return 'M' if f == 'M' else 'p1-8' if p <= 8 else 'p9-16' if p <= 16 else 'p17-24'
B = ['M', 'p1-8', 'p9-16', 'p17-24']
cnt = {t: collections.Counter(band(p, f) for q, a, f, p, o in H[t]) for t in T}
nulls = [t for t in T if t.startswith('NU')]
for b in B:
    nv = [cnt[t][b] for t in nulls]
    print(f"band {b}: K4 {cnt['K4'][b]}  nulls mean {st.mean(nv):.2f} min {min(nv)} max {max(nv)}  rank(K4>=null) {sum(v >= cnt['K4'][b] for v in nv)}/24")
byp = collections.Counter(p for q, a, f, p, o in H['K4']); print("K4 hits by p", dict(sorted(byp.items())))
nbyp = collections.Counter(p for t in nulls for q, a, f, p, o in H[t]); print("null hits by p (sum of 24)", dict(sorted(nbyp.items())))
def dec(ct, s, a, f, p, o):
    Pa, C = ALPH[a]; key = {}
    for i, ch in CRIB.items():
        j = int(s[i]); x, y = Pa.index(ch), C.index(ct[j]); key[(j if o == 'T' else i) % p] = (y - x) % 26 if f == 'V' else (y + x) % 26 if f == 'B' else (x - y) % 26
    out = []
    for i in range(97):
        j = int(s[i]); r = (j if o == 'T' else i) % p
        if r not in key: out.append('?'); continue
        y = C.index(ct[j]); kk = key[r]; out.append(Pa[(y - kk) % 26 if f == 'V' else (kk - y) % 26 if f == 'B' else (y + kk) % 26])
    return "".join(out), len(key)
def qscore(s):
    v = [QG[sum(AZ.index(c) * 26 ** (3 - k) for k, c in enumerate(s[i:i+4]))] for i in range(len(s) - 3) if '?' not in s[i:i+4]]
    return (float(np.mean(v)) if v else None), len(v)
def nc(s):  # non-crib quadgrams only
    v = [QG[sum(AZ.index(c) * 26 ** (3 - k) for k, c in enumerate(s[i:i+4]))] for i in range(94) if '?' not in s[i:i+4] and not any(i + k in CRIB for k in range(4))]
    return (float(np.mean(v)) if v else None), len(v)
res = {}
for t in T:
    rows = []
    for q, a, f, p, o in H[t]:
        d, nk = dec(T[t], P[q], a, f, p, o); m, n = qscore(d); m2, n2 = nc(d); rows.append((m2 if m2 is not None else -99, n2, m, d, q, a, f, p, o, nk))
    rows.sort(reverse=True); res[t] = rows
best = {t: max([r[0] for r in res[t] if r[1] >= 10] or [-99]) for t in T}
print("best NC (nq>=10): K4", round(best['K4'], 3), " nulls", sorted(round(best[t], 3) for t in nulls))
print("plants best NC", sorted(round(best[t], 3) for t in T if t.startswith('PL')))
print("K4 top 12 hits by NC:")
for r in res['K4'][:12]: print(f"  NC {r[0]:.3f} nq {r[1]} all {r[2] if r[2] is None else round(r[2],3)} {r[3]} perm {r[4]} {lab[r[4]][:50]} {r[5]} {r[6]} p{r[7]} {r[8]} keyknown {r[9]}")
print("K4 hits with fully determined key:", sum(1 for r in res['K4'] if r[9] == r[7]))
print("K4 hits per order family:", dict(collections.Counter(lab[q].split(':')[0] for q, *_ in H['K4'])))
print("null hits per order family:", dict(collections.Counter(lab[q].split(':')[0] for t in nulls for q, *_ in H[t])))
