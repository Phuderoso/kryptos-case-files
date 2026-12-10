#!/usr/bin/env python3
"""Independent recount for fold269 (Gate T): pure Python, brute-force pair preimages (no tables), compares with `fold269 eval`.
usage: recount269.py FOLDBIN CT SEED N    -> prints 'recount N configs mismatches M' (+ details of mismatches)"""
import subprocess, sys, random
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import importlib.util
spec = importlib.util.spec_from_file_location('mk', __file__.rsplit('/', 1)[0] + '/mk269.py'); src_text = open(spec.origin).read().replace('\nmain()\n', '\n')
mk = {}; exec(compile(src_text, 'mk269', 'exec'), mk)
FB, CT, SEED, N = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
R = random.Random(SEED); cfgs = []
for _ in range(N):
    cfgs.append((R.randrange(4), R.randrange(3), R.randrange(2), R.randrange(2), R.randrange(2), R.randrange(26), R.randrange(4), R.randrange(6), R.randrange(3), R.randrange(98), R.randrange(2)))
inp = '\n'.join(' '.join(map(str, c)) for c in cfgs) + '\n'
eo = subprocess.run([FB, 'eval', CT, '-'], input=inp, capture_output=True, text=True, check=True).stdout.splitlines()
AZ, ALPH, geometry, decx, enc1, cl = mk['AZ'], mk['ALPH'], mk['geometry'], mk['decx'], mk['enc1'], mk['cl']
CRIB = {}
for st, w in mk['CRIBS']:
    for k, ch in enumerate(w): CRIB[st + k] = ch
def preimages(src, cp, ap, ak, ac, d, cf, cs):
    out = []
    if src == 1:
        a = ALPH[ap][decx(cp, ALPH[ac].index(cf), ALPH[ak].index(cs), d)]; b = ALPH[ap][decx(cp, ALPH[ac].index(cs), ALPH[ak].index(cf), d)]
        return [(a, b)]
    for a in AZ:
        for b in AZ:
            if mk['encrypt_pair'](src, cp, ap, ak, ac, d, a, b) == (cf, cs): out.append((a, b))
    return out
cache = {}; bad = 0
for idx, c in enumerate(cfgs):
    src, cp, ap, ak, ac, d, sh, path, fold, n, o = c
    pairs, singles = geometry(sh, path, fold, n, o)
    if src == 1 or src == 0 and False: pass
    feas = 1; mism = 0; det = 1
    for f, s in pairs:
        key = (src, cp, ap, ak, ac, d, CT[f], CT[s])
        if key not in cache: cache[key] = preimages(src, cp, ap, ak, ac, d, CT[f], CT[s])
        pre = cache[key]
        if not pre: feas = 0; det = 0; break
        if len(pre) > 1: det = 0
        mism += min((CRIB.get(f) not in (None, a)) + (CRIB.get(s) not in (None, b)) for a, b in pre)
    if feas:
        for i in singles:
            a = ALPH[ap][decx(cp, ALPH[ac].index(CT[i]), 0, d)]; mism += CRIB.get(i) not in (None, a)
    else: mism = 0
    w = eo[idx].split(); cm = (int(w[2]), int(w[3]), int(w[4]))
    if cm[0] != feas or (feas and (cm[1] != mism or cm[2] != det)): bad += 1; print('MISMATCH', c, 'C', cm, 'py', (feas, mism, det))
print('recount', N, 'configs mismatches', bad)
