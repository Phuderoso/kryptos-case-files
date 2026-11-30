import random, sys
from tri245 import make, rand_cube, plaintext
rng = random.Random(int(sys.argv[1])); cells = [tuple(map(int, c.split(':'))) for c in sys.argv[2].split(',')]
for k, (p, o) in enumerate(cells):
    while True:
        pt = plaintext(rng); A, B = rand_cube(rng), rand_cube(rng); ct = make(pt, A, B, p, o)
        if '#' not in ct: break
    print(f"D{k:02d}", ct, p, o, pt, "".join(A), "".join(B))
