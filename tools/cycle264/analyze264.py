"""PREREG264 analysis: gates E / H / T inputs, K4 Part E and Part H27 labels, writes summary264.json."""
import json, os, math
from check264 import implied, score, AL, TH, AK, SC, T, cts
def load(name):
    r = {'strict': 0, 'one': 0, 'S': [], 'H': [], 'depth': 0, 'confs': 0, 'cand': 0}
    for sc in SC:
        for l in open(f'out/{name}/{sc}.txt'):
            p = l.split()
            if p[0] == 'S': r['S'].append((sc,) + tuple(p[1:]))
            elif p[0] == 'H': r['H'].append((float(p[1]), sc) + tuple(p[2:]))
            elif p[0] == 'D': r['depth'] = max(r['depth'], int(p[1]))
            elif p[0] == 'T':
                r['strict'] += int(p[p.index('strict') + 1]); r['one'] += int(p[p.index('one') + 1])
                r['confs'] += int(p[2]); r['cand'] += int(p[p.index('cand') + 1])
    r['H'].sort(reverse=True); r['Hmax'] = r['H'][0][0] if r['H'] else -99
    return r
res = {n: load(n) for n in sorted(os.listdir('out'))}
nulls = [n for n in res if n.startswith('N')]
nullmax = max(res[n]['Hmax'] for n in nulls)
plants = [l.rstrip('\n').split('\t') for l in open('plants264.tsv')]
gateE = []; gateH = []
for p in plants:
    pid, scope, x, y, g, f, M, nb, src, o, es, ct = p; pid = int(pid); x, y, g, f, M, nb, o, es = map(int, (x, y, g, f, M, nb, o, es))
    r = res[f'P{pid}']
    sc = scope if scope != 'S3' else ('S3a' if y < 2 and x >= 2 else 'S3b')
    XA, YA = SC[sc]
    if pid < 10:
        want = (sc, str(g), str(f), str(x), str(y), str(M), str(nb), src, str(o), str(1 if es >= 0 else 0), str(es))
        gateE.append({'id': pid, 'found': want in r['S'], 'lines': len(r['S'])})
    else:
        L = implied(ct, XA, YA, g, f, x, y, M, nb); s = score(L)
        top = abs(s - r['Hmax']) < 1e-4
        gateH.append({'id': pid, 'planted': round(s, 5), 'Hmax': round(r['Hmax'], 5), 'top': top, 'above_nullmax': s > nullmax,
                      'pass': top and s > nullmax, 'frag': ''.join('_' if v == 26 else chr(65 + v) for v in L)})
k4 = res['K4']
ge = sum(e['found'] for e in gateE); gh = sum(h['pass'] for h in gateH)
nge = sum(res[n]['Hmax'] >= k4['Hmax'] for n in nulls); p = (1 + nge) / (1 + len(nulls))
nm = [res[n]['Hmax'] for n in nulls]; mu = sum(nm) / len(nm); sd = math.sqrt(sum((v - mu) ** 2 for v in nm) / (len(nm) - 1))
labE = 'EXACT-EXCL' if ge >= 9 and k4['strict'] == 0 and k4['one'] == 0 else ('GATE-E-FAIL' if ge < 9 else 'SURVIVORS')
labH = ('INSUFFICIENT-DISCRIMINATION' if gh < 8 else ('NO-SIGNAL' if p > 0.05 else 'SIGNAL-CANDIDATE'))
S = {'gateE': gateE, 'gateE_pass': ge, 'gateH': gateH, 'gateH_pass': gh, 'nullmax': nullmax, 'null_mean': mu, 'null_sd': sd,
     'K4': {'strict': k4['strict'], 'one': k4['one'], 'S': k4['S'][:20], 'depth': k4['depth'], 'confs': k4['confs'], 'cand': k4['cand'],
            'Hmax': k4['Hmax'], 'top5': k4['H'][:5], 'rank_p': p, 'z': (k4['Hmax'] - mu) / sd},
     'nulls': {n: {'Hmax': res[n]['Hmax'], 'strict': res[n]['strict'], 'one': res[n]['one'], 'depth': res[n]['depth']} for n in nulls},
     'weakest_H_plant_margin': min(h['planted'] for h in gateH) - nullmax, 'labels': {'PartE': labE, 'PartH27': labH}}
json.dump(S, open('summary264.json', 'w'), indent=1)
print('gate E', ge, '/10', [e['id'] for e in gateE if not e['found']]); print('gate H', gh, '/10', [(h['id'], h['planted'], h['Hmax'], h['top']) for h in gateH if not h['pass']])
print('null Hmax', round(min(nm), 4), '..', round(nullmax, 4), 'mean', round(mu, 4), 'sd', round(sd, 4))
print('K4 strict', k4['strict'], 'one', k4['one'], 'depth', k4['depth'], 'Hmax', round(k4['Hmax'], 5), 'rank p', round(p, 3), 'z', round(S['K4']['z'], 2))
for h in k4['H'][:5]: print('  K4 top', h)
print('nulls strict/one', sum(res[n]['strict'] for n in nulls), sum(res[n]['one'] for n in nulls))
print('weakest H plant margin', round(S['weakest_H_plant_margin'], 4)); print('labels', S['labels'])
