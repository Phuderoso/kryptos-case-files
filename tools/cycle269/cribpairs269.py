#!/usr/bin/env python3
"""How many crib cells have a crib partner, per raw fold geometry (orientation 0): the count I-422 as first written needed (>= 4 pairs), for the discrimination note of case 252."""
import collections, os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mk269.py')).read().replace('\nmain()\n', '\n'); mk = {}; exec(compile(src, 'mk', 'exec'), mk)
crib = set(range(21, 34)) | set(range(63, 74)); dist = collections.Counter(); by = collections.defaultdict(list)
for sh in range(4):
    for path in range(6):
        for fold in range(3):
            for n in range(98):
                pairs, _ = mk['geometry'](sh, path, fold, n, 0); cc = sum(1 for f, s in pairs if f in crib and s in crib); dist[cc] += 1; by[(sh, fold)].append(cc)
tot = sum(dist.values()); print('raw geometries', tot, 'crib-crib pairs histogram', sorted(dist.items()))
print('with < 4 crib-crib pairs: %d (%.1f %%); with 0: %d' % (sum(v for k, v in dist.items() if k < 4), 100 * sum(v for k, v in dist.items() if k < 4) / tot, dist[0]))
for k, v in sorted(by.items()): print('shape', ['14x7', '7x14', '2x49', '49x2'][k[0]], 'fold', ['H', 'V', 'HV'][k[1]], 'min', min(v), 'max', max(v))
