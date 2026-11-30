"""Cycle 246 Part B (PREREG246, I-416): power gate for an English search over case 231's 23 two-cube Trifid SAT cells.
usage: partb246.py plants OUT.tsv | jobs PLANTS.tsv KIND OUT.txt [cells] | score PLANTS.tsv SAOUT.txt
One plant per K4 SAT cell (seed 209811; random A, B; English from K123pt with cribs; redrawn until no '#' is carved).
SA (sa246.c, LAM = MU = 20, T 1.0 -> 0.05, 4 restarts x 40,000 moves, start B = SAT model from tri245.solve).
Recovered = best crib-exact decrypt matches the planted plaintext at >= 87 / 97 letters."""
import sys, random
from tri245 import make, rand_cube, plaintext, eqs, solve
CELLS = [(p, 0) for p in (5, 7, 10, 16, 23, 29)] + [(p, 1) for p in (6, 7, 13, 17, 18, 19, 30, 67, 70, 71, 75, 76, 85, 88, 89, 92, 93)]
R, IT, SEED_SA = 4, 40000, 209814
def plants(out):
    rng = random.Random(209811)
    with open(out, 'w') as f:
        for k, (p, o) in enumerate(CELLS):
            while True:
                pt = plaintext(rng); A, B = rand_cube(rng), rand_cube(rng); ct = make(pt, A, B, p, o)
                if '#' not in ct: break
            f.write(f"PB{k:02d}\t{ct}\t{p}\t{o}\t{pt}\t{''.join(A)}\t{''.join(B)}\n")
def jobs(texts, cells, out):
    n = 0
    with open(out, 'w') as f:
        for lab, ct, p, o in texts:
            if (p, o) not in cells: continue
            ok, cub = solve(eqs(ct, p, o), model=True)
            f.write(f"{lab} {ct} {p} {o} {SEED_SA * 1000 + n} {R} {IT} {''.join(cub['B']) if ok else 'UNSAT'}\n"); n += 1
if __name__ == "__main__":
    c = sys.argv[1]
    if c == 'plants': plants(sys.argv[2])
    elif c == 'jobs':
        kind = sys.argv[3]; cells = set(CELLS) if len(sys.argv) < 6 else {tuple(map(int, x.split(':'))) for x in sys.argv[5].split(',')}
        if kind == 'plants':
            T = [(l.split('\t')[0], l.split('\t')[1], int(l.split('\t')[2]), int(l.split('\t')[3])) for l in open(sys.argv[2])]
            T = [t for t in T if (t[2], t[3]) in cells]
        else:   # K4 + the 12 Part A nulls, at the given cells only
            import json
            from kryptos_text import K4
            base = [("K4", K4)] + [tuple(x) for x in json.load(open('cfgA246.json'))['nulls']]
            T = [(lab, ct, p, o) for (p, o) in sorted(cells, key=lambda x: (x[1], x[0])) for lab, ct in base]
        jobs(T, cells, sys.argv[4])
    elif c == 'score':
        P = {l.split('\t')[0]: l.rstrip('\n').split('\t') for l in open(sys.argv[2])}
        for l in open(sys.argv[3]):
            x = l.split()
            if x[0] in P and len(x) > 6:
                m = sum(a == b for a, b in zip(x[6], P[x[0]][4])); print(x[0], x[1], x[2], "qmean", x[3], "match", m, "RECOVERED" if m >= 87 else "not")
            else: print(" ".join(x[:4]))
