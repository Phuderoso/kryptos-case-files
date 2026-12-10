#!/usr/bin/env python3
"""Cycle 269 driver: run269.py FOLDBIN QG|- OUTDIR   (reads data k4.txt path from env K4, nulls269.tsv and plants269.tsv in the cwd)
Runs fold269 census on K4, the nulls and the plants; checks every plant against its planted configuration (own parsing of HIT lines)."""
import os, subprocess, sys, re
FB, QG, OUT = sys.argv[1:4]; os.makedirs(OUT, exist_ok=True)
SRCN = ['S1', 'S2', 'S3a', 'S3b']; CPN = ['V', 'B', 'VB']
def run(ct, label):
    o = subprocess.run([FB, 'run', ct, QG, label], capture_output=True, text=True, check=True).stdout
    open(os.path.join(OUT, f'{label}.txt'), 'w').write(o); return o
def parse(o):
    d = {'hits': [], 'best': []}
    for l in o.splitlines():
        w = l.split()
        if l.startswith('SUM'): d['sum'] = {w[i]: w[i + 1] for i in range(2, 20, 2)}; d['line'] = l
        elif l.startswith('HIST'): d['hist'] = list(map(int, w[2:]))
        elif l.startswith('BEST'): d['best'].append((float(w[4]), l))
        elif l.startswith('HIT'): d['hits'].append(l)
    return d
k4 = open(os.environ['K4']).read().strip()
res = {}
if not os.environ.get('SKIP_K4'):
    res['K4'] = parse(run(k4, 'K4')); print(res['K4']['line'])
nulls = [l.rstrip('\n').split('\t') for l in open('nulls269.tsv')]
for n in nulls:
    res[n[0]] = parse(run(n[2], n[0])); d = res[n[0]]
    print(n[0], n[1], 'strict', d['sum']['strict'], 'oneW', d['sum']['oneW'], 'maxm', d['sum']['maxm'], 'bestQ', d['best'][0][0] if d['best'] else None)
rec = 0; plantrows = []
for l in open('plants269.tsv'):
    p = l.rstrip('\n').split('\t'); pid, kind, src, cp, ap, ak, ac, d_ = p[0], p[2], int(p[3]), int(p[4]), p[5], p[6], p[7], p[8]
    ct, pt, pairs = p[14], p[15], p[16]
    d = parse(run(ct, pid)); res[pid] = d; limit = 0 if kind == 'strict' else 1
    want = f' {SRCN[src]} {CPN[cp]} ap{ap} ak{ak} ac{ac} d{d_} '
    target = set(pairs.split(',')) if src < 2 else None
    found = False
    for h in d['hits']:
        if want not in h: continue
        m = int(re.search(r'mism(\d+)', h).group(1)); pl = h.split('pairs=')[1].split(',')
        if m <= limit and ((set(pl) == target) if src < 2 else (pl == pairs.split(','))) :
            # unordered compare for S1/S2: pairs are (first,second) with i<j in the unit; the plant geometry may list them by grid order
            found = True
        elif m <= limit and src < 2:
            norm = lambda s: {tuple(sorted(map(int, x.split(':')))) for x in s}
            if norm(pl) == norm(target): found = True
    topq = d['best'][0][1] if d['best'] else ''
    topq_is_hit = bool(d['best']) and want in topq and int(re.search(r'mism(\d+)', topq).group(1)) <= limit
    plantrows.append((pid, kind, SRCN[src], found, len(d['hits']), topq_is_hit, d['sum']['strict'], d['sum']['oneW']))
    rec += found
    print(pid, kind, SRCN[src], 'recovered' if found else 'MISSED', 'hits', len(d['hits']), 'top-Q is a hit' if topq_is_hit else 'top-Q not a hit')
print('PLANTS recovered', rec, 'of', len(plantrows))
