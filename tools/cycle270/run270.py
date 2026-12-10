"""Cycle 270 driver (PREREG270). Runs inside WORK (gn217, qg270 binaries; alpha.bin, themed144.bin, bank.bin, all.bin, keys270.bin,
plants270.tsv, qplants270.tsv, nulls270.tsv, qg.bin, quadgrams.json, check237.py). Stages, in this order:
  plants : gate P, 24 gn217 plants (direct: Y stride 1000 at the planted Y's residue; bank / all: row stride 2000 at the planted row's residue),
           each H line re-derived by tools/cycle237/check237.py (unchanged); PASS = the planted (perm, dir, ix, X, Y, form, window) is among the
           H lines and its decrypt differs from the planted plaintext in <= 1 letter.
  qplants: gate Q, 6 quadgram plants through qg270 (full Part Q search); PASS = the top-1 decrypt equals the planted plaintext.
  nulls  : 6 shuffled-K4 nulls: gn217 direct (full), bank and all.bin at row stride 10; qg270 (full Part Q).
  k4     : ONLY with the explicit flag --k4 (I-545): gn217 direct / bank / all.bin at full scale; qg270.
Each external call has its own timeout; the whole driver is meant to run under `setsid -w timeout ...` (one owned process group).
usage: python3 run270.py WORK OUT STAGE [--k4]"""
import sys, os, subprocess, json, time
WORK, OUT, STAGE = sys.argv[1:4]; K4FLAG = '--k4' in sys.argv
os.chdir(WORK); os.makedirs(OUT, exist_ok=True)
ENV = dict(os.environ, OMP_NUM_THREADS=os.environ.get('OMP_NUM_THREADS', '8')); TSTAR = '-4.60'
def gn(ct, scope, rs=1, ro=0, maxprint=100000, tmo=600):
    args = ['./gn217', ct, 'x', 'alpha.bin', 'alpha.bin'] if scope == 'direct' else ['./gn217', ct, scope + '.bin', 'themed144.bin', 'themed144.bin']
    return subprocess.run(args + ['keys270.bin', str(rs), str(ro), str(maxprint)], capture_output=True, text=True, env=ENV, timeout=tmo, check=True).stdout
def qg(ct, tmo=300):
    return subprocess.run(['./qg270', ct, 'themed144.bin', 'keys270.bin', 'qg.bin', TSTAR], capture_output=True, text=True, env=ENV, timeout=tmo, check=True).stdout
def tline(o): return [l for l in o.splitlines() if l.startswith('T ')][0]
def summ(o): return {l.split()[0]: l for l in o.splitlines() if l[:2] in ('S ', 'A ')} | {'best': [l for l in o.splitlines() if l.startswith('B ')][0]}
log = open(os.path.join(OUT, 'run270.log'), 'a')
def say(*a):
    s = time.strftime('%H:%M:%S ') + ' '.join(map(str, a)); print(s, flush=True); log.write(s + '\n'); log.flush()
t0 = time.time()
if STAGE == 'plants':
    K = open('keys270.bin', 'rb').read(); npass = 0
    for l in open('plants270.tsv'):
        pid, scope, ct, qi, dr, ix, x, y, f, w, seat, pt = l.rstrip('\n').split('\t')
        if scope == 'direct': o = gn(ct, 'direct', 1000, int(y) % 1000); pf, xa = 'x', 'alpha.bin'
        else: o = gn(ct, scope, 2000, int(qi) % 2000); pf, xa = scope + '.bin', 'themed144.bin'
        open(os.path.join(OUT, f'p{pid}.txt'), 'w').write(o); open(os.path.join(OUT, f'ct{pid}.txt'), 'w').write(ct)
        c = subprocess.run([sys.executable, 'check237.py', os.path.join(OUT, f'ct{pid}.txt'), pf, xa, xa, 'keys270.bin', os.path.join(OUT, f'p{pid}.txt')],
                           capture_output=True, text=True, check=True)
        open(os.path.join(OUT, f'c{pid}.tsv'), 'w').write(c.stdout); kw = K[int(w) * 97:(int(w) + 1) * 97]; ok = False; n = 0; mism = c.stderr.strip()
        for cl in c.stdout.splitlines():
            t = cl.split('\t'); d = dict(kv.split('=') for kv in t[0].split()[1:]); n += 1
            same = (int(d['perm']) == int(qi) and int(d['X']) == int(x) and int(d['Y']) == int(y) and int(d['form']) == int(f)
                    and K[int(d['w']) * 97:(int(d['w']) + 1) * 97] == kw and (scope == 'direct' or (int(d['dir']) == int(dr) and int(d['ix']) == int(ix))))
            if same and sum(a != b for a, b in zip(t[6], pt)) <= 1: ok = True
        npass += ok; say('plant', pid, scope, 'seat', seat, 'H lines', n, 'PASS' if ok else 'FAIL', '|', tline(o), '|', mism)
    say('GATE P', npass, 'of 24', f'{time.time() - t0:.0f}s')
elif STAGE == 'qplants':
    npass = 0
    for l in open('qplants270.tsv'):
        pid, ct, x, y, f, w, pt = l.rstrip('\n').split('\t'); o = qg(ct); open(os.path.join(OUT, f'{pid}.txt'), 'w').write(o)
        b = [l for l in o.splitlines() if l.startswith('B ')][0].split(); ok = b[-1] == pt; npass += ok
        say('qplant', pid, 'PASS' if ok else 'FAIL', 'top', b[1], 'planted X Y form w', x, y, f, w, '| top', ' '.join(b[2:6]), '|', summ(o)['S'], '|', summ(o)['A'])
    say('GATE Q', npass, 'of 6', f'{time.time() - t0:.0f}s')
elif STAGE == 'nulls':
    res = []
    for l in open('nulls270.tsv'):
        seed, ct, sha = l.rstrip('\n').split('\t'); r = {'seed': int(seed)}
        for scope, rs in (('direct', 1), ('bank', 10), ('all', 10)):
            o = gn(ct, scope, rs, 0); open(os.path.join(OUT, f'null{seed}_{scope}' + ('_r10' if rs == 10 else '') + '.txt'), 'w').write(o); r[scope] = tline(o)
        o = qg(ct); open(os.path.join(OUT, f'null{seed}_qg.txt'), 'w').write(o); r['qg'] = summ(o)
        res.append(r); say('null', seed, r['direct'], '|', r['bank'], '|', r['all'], '|', r['qg']['S'], '|', r['qg']['A'], f'{time.time() - t0:.0f}s')
    json.dump(res, open(os.path.join(OUT, 'nulls270.json'), 'w'), indent=1)
elif STAGE == 'k4':
    if not K4FLAG: sys.exit('refusing: the K4 stage needs the explicit flag --k4 (I-545)')
    k4 = open('k4.txt').read().strip(); r = {}
    for scope in ('direct', 'bank', 'all'):
        o = gn(k4, scope, 1, 0, tmo=900); open(os.path.join(OUT, f'k4_{scope}.txt'), 'w').write(o); r[scope] = tline(o); say('K4', scope, r[scope], f'{time.time() - t0:.0f}s')
    o = qg(k4); open(os.path.join(OUT, 'k4_qg.txt'), 'w').write(o); r['qg'] = summ(o); say('K4 qg', r['qg']['S'], '|', r['qg']['A'], '|', r['qg']['best'][:60])
    json.dump(r, open(os.path.join(OUT, 'k4_270.json'), 'w'), indent=1)
else: sys.exit('unknown stage')
