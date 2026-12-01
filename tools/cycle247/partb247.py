"""Cycle 247 T2 (PREREG247, I-424): power of case 232's English search at the single 'testable' two-cube Trifid cell 7:o0.
usage: partb247.py plants OUT.tsv | nulls OUT.tsv | jobs PLANTS.tsv NULLS.tsv OUT.txt | score PLANTS.tsv SAOUT.txt
10 new plants at (p 7, o0) (seed 209817; random A, B; 73 English letters from K123pt with the cribs; redrawn until no '#'
is carved), exactly the generator of partb246.plants.  12 fresh nulls (seed 209819, shuffles of the 97 carved letters).
SA = sa246.c unchanged (sha 4cef65a6...), R 4 x IT 40,000, job seed = 209818*1000 + job index; start B = SAT model.
K4 is re-run at 7:o0 with the new SA seed (replicate of case 232's line).  Recovered = >= 87/97 letters."""
import sys, random
from tri245 import make, rand_cube, plaintext, eqs, solve
from kryptos_text import K4
P, O, R, IT, SEED_SA = 7, 0, 4, 40000, 209818
if __name__ == "__main__":
    c = sys.argv[1]
    if c == 'plants':
        rng = random.Random(209817)
        with open(sys.argv[2], 'w') as f:
            for k in range(10):
                while True:
                    pt = plaintext(rng); A, B = rand_cube(rng), rand_cube(rng); ct = make(pt, A, B, P, O)
                    if '#' not in ct: break
                f.write(f"PC{k:02d}\t{ct}\t{P}\t{O}\t{pt}\t{''.join(A)}\t{''.join(B)}\n")
    elif c == 'nulls':
        rng = random.Random(209819)
        with open(sys.argv[2], 'w') as f:
            for k in range(12):
                l = list(K4); rng.shuffle(l); f.write(f"NC{k:02d}\t{''.join(l)}\n")
    elif c == 'jobs':
        T = [(l.split('\t')[0], l.split('\t')[1]) for l in open(sys.argv[2])] + [("K4", K4)] + [tuple(l.split()) for l in open(sys.argv[3])]
        with open(sys.argv[4], 'w') as f:
            for n, (lab, ct) in enumerate(T):
                ok, cub = solve(eqs(ct, P, O), model=True)
                f.write(f"{lab} {ct} {P} {O} {SEED_SA * 1000 + n} {R} {IT} {''.join(cub['B']) if ok else 'UNSAT'}\n")
    elif c == 'score':
        PL = {l.split('\t')[0]: l.rstrip('\n').split('\t') for l in open(sys.argv[2])}
        for l in open(sys.argv[3]):
            x = l.split()
            if x[0] in PL and len(x) > 6:
                m = sum(a == b for a, b in zip(x[6], PL[x[0]][4])); print(x[0], x[1], x[2], "qmean", x[3], "match", m, "RECOVERED" if m >= 87 else "not")
            else: print(" ".join(x[:7]))
