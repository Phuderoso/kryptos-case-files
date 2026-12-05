#!/usr/bin/env python3
"""Post-run helper (cycle 260, declared deviation): pn260.py run wrote every result line to run260.log and then stopped at
json.dump (numpy int64 in the summary dict). This parses run260.log into summary260.json without re-running anything.
Usage: summ260.py run260.log > summary260.json"""
import json, re, sys
L = open(sys.argv[1]).read().splitlines(); S = dict(source='parsed from run260.log by summ260.py', plants=[], A_table=[], D_sel=[])
for l in L:
    if l.startswith('pn260 run'): S['tool_sha'] = l.split()[4]
    if l.startswith('plant '): S['plants'].append(l)
    if l.startswith('GATE'): S.setdefault('gates', []).append(l)
    if l.startswith('A family'): S['A_family'] = l
    if l.startswith('D direct'): S['D_family'] = l
    if l.startswith('E English'): S['E'] = l
    m = re.match(r"  (\w\w)-(\w)-(\w+) p(\d+) w(\d) +M +(\d+) \((\d+), f(\d+)\) \| (\d+)\.\.(\d+) \(([\d.]+)\) \| e <= (-?\d+)", l)
    if m:
        g = m.groups(); S['A_table'].append(dict(alph=g[0], sign=g[1], order=g[2], p=int(g[3]), w=int(g[4]), M=int(g[5]), n_at_max=int(g[6]),
                                                 frame=int(g[7]), null_min=int(g[8]), null_max=int(g[9]), null_mean=float(g[10]), excl_e=int(g[11])))
    m = re.match(r"  D (\S+ p\d+ w\d) +load +(\d+) +p ([\d.]+)", l)
    if m: S['D_sel'].append(dict(cell=m.group(1), load=int(m.group(2)), p=float(m.group(3))))
json.dump(S, sys.stdout, indent=1)
