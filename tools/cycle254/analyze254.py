"""Gates + labels (PREREG254). Usage: analyze254.py RUNDIR ALPHA THEMED SWBIN   -> summary254.json + stdout."""
import sys, json, subprocess, random, re
from common254 import *
import os
if os.environ.get("K4X"): K4 = os.environ["K4X"]
R, A, T_, SW = sys.argv[1:5]
AL, TH = load(A, NA), load(T_, NT)
def rdnull(f):
    rows = [l.split() for l in open(f'{R}/{f}.txt') if l.strip()]
    return [float(r[1]) for r in rows], [[int(x) for x in r[2:6]] for r in rows]
def parse_eval(f):
    L = open(f'{R}/{f}.txt').read().splitlines(); d = {'T': float(L[0].split()[1]), 'w': []}
    for l in L[1:5]:
        t = l.split(); d['w'].append(dict(maxh=int(t[3]), id=int(t[5]), map=int(t[7]), k=int(t[9]), tail=float(t[11])))
    d['mapT'] = [float(l.split()[3]) for l in L[5:13]]
    return d
def pfw(x, dist): return (1 + sum(1 for y in dist if y >= x - 1e-9)) / (len(dist) + 1)
S = {}
k4 = parse_eval('k4_eval'); S['k4'] = k4
n1, h1 = rdnull('null_N1'); n2, h2 = rdnull('null_N2'); nc, hc = rdnull('null_cal')
S['n'] = dict(N1=len(n1), N2=len(n2), cal=len(nc))
S['p_fw'] = dict(N1=pfw(k4['T'], n1), N2=pfw(k4['T'], n2))
S['null_max'] = dict(N1=max(n1), N2=max(n2)); S['null_mean'] = dict(N1=sum(n1) / len(n1), N2=sum(n2) / len(n2))
S['null_q95'] = dict(N1=sorted(n1)[int(.95 * len(n1))], N2=sorted(n2)[int(.95 * len(n2))])
S['per_w_p'] = [dict(w=w, K4_maxh=k4['w'][w]['maxh'], p_N1=pfw(k4['w'][w]['tail'], [LT for LT in [logtail(w, h[w]) for h in h1]]),
                     p_N2=pfw(k4['w'][w]['tail'], [logtail(w, h[w]) for h in h2])) for w in range(4)]
S['cal_p_le_05'] = sum(1 for x in nc if pfw(x, n1) <= 0.05)
# G1 independent recount
bad = 0
cmdbase = lambda *a: subprocess.run([SW, 'cell', A, T_, K4] + [str(x) for x in a], capture_output=True, text=True).stdout.strip()
ct4 = [ord(c) - 65 for c in K4]
for w in range(4):
    e = k4['w'][w]; hp = cell_h(AL, TH, ct4, e['id'], e['map'], e['k'], w)
    if hp != e['maxh'] or int(cmdbase(e['id'], e['map'], e['k'], w)) != hp: bad += 1
rng = random.Random(209855); over = 0
for _ in range(20000):
    m = rng.randint(1, 8); idn = rng.randrange(NT * NT) if m >= 7 else rng.randrange(NA + NT + 1); k = rng.randrange(26); w = rng.randrange(4)
    if cell_h(AL, TH, ct4, idn, m, k, w) > k4['w'][w]['maxh']: over += 1
S['G1'] = dict(argmax_mismatch=bad, sampled_cells_above_C_max=over)
# gate P / E
def gate(prefix, n):
    res = []
    for line in open(f'{R}/plants254.tsv'):
        t = line.rstrip('\n').split('\t')
        if not t[0].startswith(prefix): continue
        nm, idn, m, k, wp, ne, ct = t[0], int(t[1]), int(t[2]), int(t[3]), int(t[4]), int(t[5]), [ord(c) - 65 for c in t[6]]
        h = cell_h(AL, TH, ct, idn, m, k, wp); Tp = logtail(wp, h); ev = parse_eval(f'plant_{nm}')
        res.append(dict(name=nm, map=m, wp=wp, planted_h=h, planted_T=round(Tp, 4), found_T=ev['T'], ok=(ev['T'] >= Tp - 1e-6 and pfw(ev['T'], n1) <= 0.01)))
    return res
GP, GE = gate('P', 20), gate('E', 10)
S['gateP'] = dict(pass_=sum(r['ok'] for r in GP), of=len(GP), rows=GP); S['gateE'] = dict(pass_=sum(r['ok'] for r in GE), of=len(GE), rows=GE)
# labels
gates_ok = S['G1']['argmax_mismatch'] == 0 and S['G1']['sampled_cells_above_C_max'] == 0 and S['gateP']['pass_'] >= 18 and S['gateE']['pass_'] >= 9 and 2 <= S['cal_p_le_05'] <= 20
S['gates_ok'] = gates_ok
S['excl_strict'] = all(k4['w'][w]['maxh'] < 23 for w in range(4))
S['stat_label'] = 'LEAD-STAT' if (S['p_fw']['N1'] < 0.05 and S['p_fw']['N2'] < 0.05) else 'NO-SIGNAL'
S['label'] = 'INSUFFICIENT-DISCRIMINATION' if not gates_ok else ('EXACT-EXCL (strict, <=1 error) + ' + S['stat_label'] if S['excl_strict'] else 'STRICT-HIT-INVESTIGATE')
json.dump(S, open(f'{R}/summary254.json', 'w'), indent=1)
print(json.dumps({k: v for k, v in S.items() if k not in ('gateP', 'gateE')}, indent=1)); print('gateP', S['gateP']['pass_'], '/', S['gateP']['of'], 'gateE', S['gateE']['pass_'], '/', S['gateE']['of'])
