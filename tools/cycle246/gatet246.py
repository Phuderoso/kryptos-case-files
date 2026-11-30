"""Gate T (cycle 246): sa246.c's decrypt map (re-implemented here line by line) == tri245.decode on random (A, B, p, o)."""
import random, sys
from tri245 import decode, rand_cube, SYM
def src(p, o, N=97):
    S = [None]*N
    for b in range(0, N, p):
        L = min(p, N-b)
        for i in range(L):
            S[b+i] = [((b+(q*L+i)//3, (q*L+i)%3) if o == 0 else (b+(3*i+q)%L, (3*i+q)//L)) for q in range(3)]
    return S
def cdec(ct, A, B, p, o):
    Bc = {s: t for t, s in enumerate(B)}; out = []
    for tr in src(p, o):
        c = 0
        for j, a in tr:
            cell = Bc[ct[j]]; d = cell//9 if a == 0 else (cell//3) % 3 if a == 1 else cell % 3; c = c*3+d
        out.append(A[c])
    return "".join(out)
if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1])); n = int(sys.argv[2]); bad = 0
    from kryptos_text import K4
    for _ in range(n):
        A, B = rand_cube(rng), rand_cube(rng); p = rng.randint(1, 97); o = rng.randint(0, 1)
        l = list(K4); rng.shuffle(l); ct = "".join(l)
        bad += cdec(ct, A, B, p, o) != decode(ct, A, B, p, o)
    print("gateT", n, "mismatches", bad)
