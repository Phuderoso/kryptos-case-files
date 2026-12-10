#!/usr/bin/env python3
"""Cycle 266 (case 251) driver. Resumable: every stage writes into OUT and skips work already done.
usage: run266.py SUPPORT OUT stage   (stage: census | frames | anneal | deep | recount)
SUPPORT holds k4.txt, qg.bin, bank.bin, all.bin, nulls266.tsv, plants266.tsv, gm266 (compiled).
Registered parameters (PREREG266): anneal R 2 x 4,000,000 iterations, seed 209950; null pools 60 (L 6) / 100 (L 7) primers per
null drawn with random.Random(209949); deep stage R 8 x 16,000,000 on K4's top 5 per L; frames stride 20, L 2-3 strict, L 2 one-error."""
import os, sys, subprocess, random, glob
SUP, OUT, stage = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(OUT, exist_ok=True)
GM = os.path.join(SUP, 'gm266'); QG = os.path.join(SUP, 'qg.bin')
K4 = open(os.path.join(SUP, 'k4.txt')).read().strip()
NULLS = [l.rstrip('\n').split('\t') for l in open(os.path.join(SUP, 'nulls266.tsv'))]
PLANTS = [l.rstrip('\n').split('\t') for l in open(os.path.join(SUP, 'plants266.tsv'))]
TEXTS = [('K4', K4)] + [(n[0], n[2]) for n in NULLS]
PT = {p[0]: p[8] for p in PLANTS}
def done(fn, lab):
    return os.path.exists(fn) and ('END ' + lab) in open(fn).read()
if stage == 'census':      # direct, every primer, L 2-8 (one-error L <= 7); F lines at L 6-7
    jobs = [(n, ct) for n, ct in TEXTS] + [(p[0], p[8]) for p in PLANTS if p[1] == '-']
    for n, ct in jobs:
        for part, (lo, hi, onee, lst) in {'a': (2, 5, 1, 0), 'b': (6, 7, 1, 2 if n.startswith('P') else 1), 'c': (8, 8, 0, 0)}.items():
            if part == 'c' and n.startswith('P'): continue
            fn = os.path.join(OUT, f'census_{n}_{part}.txt')
            if done(fn, n): continue
            with open(fn + '.tmp', 'w') as f:
                subprocess.run([GM, 'census', ct, '-', n, '0', str(lo), str(hi), '0', '1', str(onee), str(lst)], stdout=f, check=True)
            os.replace(fn + '.tmp', fn)
elif stage == 'frames':    # behind bank / all.bin, stride 20, L 2-3 strict and L 2 one-error; plants on their own frame
    for n, ct in TEXTS:
        for setn in ('bank', 'all'):
            for ix in (0, 1):
                for (lo, hi, onee) in ((2, 2, 1), (3, 3, 0)):
                    fn = os.path.join(OUT, f'frames_{n}_{setn}_ix{ix}_L{lo}.txt')
                    if done(fn, n): continue
                    with open(fn + '.tmp', 'w') as f:
                        subprocess.run([GM, 'census', ct, os.path.join(SUP, setn + '.bin'), n, str(ix), str(lo), str(hi), '0', '200000', str(onee), '0', '20'], stdout=f, check=True)
                    os.replace(fn + '.tmp', fn)
    for p in PLANTS:
        if p[1] == '-': continue
        fn = os.path.join(OUT, f'frames_{p[0]}.txt')
        if done(fn, p[0]): continue
        with open(fn + '.tmp', 'w') as f:
            subprocess.run([GM, 'census', p[8], os.path.join(SUP, p[1]), p[0], p[3], p[4], p[4], p[2], str(int(p[2]) + 1), '1', '2'], stdout=f, check=True)
        os.replace(fn + '.tmp', fn)
elif stage in ('anneal', 'deep'):
    cfg = []
    if stage == 'anneal':
        R_, IT = '2', '4000000'
        for n, ct in TEXTS:
            for L in (6, 7):
                F = [l.split()[5] for l in open(os.path.join(OUT, f'census_{n}_b.txt')) if l.startswith('F ') and l.split()[3] == str(L)]
                if os.environ.get('SMOKE_CAP'): F = F[:int(os.environ['SMOKE_CAP'])]
                if n != 'K4':
                    F = sorted(random.Random(209949 * 10 + int(n[4:]) * 2 + L).sample(F, min(len(F), 60 if L == 6 else 100)))
                cfg += [(n, ct, f'{n}_L{L}_{pr}', L, pr) for pr in F]
        for p in PLANTS[:16]:
            cfg.append((p[0], p[8], f'{p[0]}_L{p[4]}_{p[5]}', int(p[4]), p[5]))
    else:
        R_, IT = '8', '16000000'
        for L in (6, 7):
            rows = [l.split() for f in glob.glob(os.path.join(OUT, 'sa_*.txt')) for l in open(f) if l.startswith('S K4_L%d_' % L)]
            rows.sort(key=lambda r: -float(r[6]))
            cfg += [('K4', K4, 'deep_' + r[1], L, r[5]) for r in rows[:5]]
    have = set()
    pref = 'sa_' if stage == 'anneal' else 'deep_'
    for f in glob.glob(os.path.join(OUT, pref + '*.txt')):
        have |= {l.split()[1] for l in open(f) if l.startswith('S ')}
    todo = [c for c in cfg if c[2] not in have]
    if os.environ.get('ONLY'):   # resume filter for a chunk (e.g. ONLY=P,_L6_): results do not depend on order (per-config seeds)
        keys = os.environ['ONLY'].split(',')
        todo = [c for c in todo if any(c[2].startswith(k) if k.endswith('P') or k == 'P' else k in c[2] for k in keys)]
    print(stage, 'configs', len(cfg), 'todo', len(todo), flush=True)
    by = {}
    for c in todo: by.setdefault(c[1], []).append(c)
    W = 8; shards = [[] for _ in range(W)]
    for j, c in enumerate(todo): shards[j % W].append(c)
    procs = []
    for w, sh_ in enumerate(shards):
        if not sh_: continue
        # one gm266 process per (shard, text) group
        out = open(os.path.join(OUT, f'{pref}{w}.txt'), 'a')
        groups = {}
        for c in sh_: groups.setdefault(c[1], []).append(c)
        script = []
        for ct, cs in groups.items():
            inp = ''.join(f'{c[2]} 0 0 {c[3]} {c[4]}\n' for c in cs)
            script.append((ct, inp))
        procs.append((out, script))
    import threading
    def worker(out, script):
        for ct, inp in script:
            subprocess.run([GM, 'sa', ct, '-', QG, R_, IT, '209950'], input=inp, stdout=out, text=True, check=True)
            out.flush()
    ths = [threading.Thread(target=worker, args=p) for p in procs]
    for t in ths: t.start()
    for t in ths: t.join()
    print(stage, 'done', flush=True)
