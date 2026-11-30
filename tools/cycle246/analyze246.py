"""Cycle 246 analysis (PREREG246): Part A gate A-P and counts; Part B gate B-P and K4 / null scores at testable cells."""
import json, collections, os
from ser246 import sigma, GRID, SUBS
cfg = json.load(open('cfgA246.json')); res = json.load(open('resA246.json'))
print("== Part A (serpentine 14x7, 98 null slots x 6 read-offs x 2 directions; periodic V/B/A, p 1-24, AZ/KA/AZKA/KAAZ, T/S)")
print("distinct permutations", res['K4']['nperm'], "x substitution cells", len(SUBS))
for lab in ['K4'] + [n for n, _ in cfg['nulls']]:
    print(lab, "hits", len(res[lab]['hits']))
ok = 0
for r in cfg['plants']:
    s_true = sigma(*r['g']); a, f, p, o = r['sub']
    found = any(sigma(*h[:3]) == s_true and h[3:] == [a, f, p, o] for h in res[r['label']]['hits'])
    ok += found
    byp = collections.Counter(h[5] for h in res[r['label']]['hits'])
    print(r['label'], "true", r['g'], r['sub'], "found" if found else "MISSED", "hits", len(res[r['label']]['hits']), "min hit p", min(byp) if byp else None)
print("gate A-P", ok, "/ 10")
print("== Part B")
for l in open('gateB246.txt'): print(l.rstrip())
rec = sum(1 for l in open('gateB246.txt') if l.split()[-1] == 'RECOVERED'); print("gate B-P recovered", rec, "/ 23")
if os.path.exists('saB_k4nulls.txt'):
    for l in open('saB_k4nulls.txt'): print(l.rstrip()[:200])
