"""Shuffled-K4 nulls (PREREG264): fresh seeds 209913-209936, random.Random(seed).shuffle of the 97 carved letters."""
import random
K4 = open('k4.txt').read().strip()
with open('nulls264.tsv', 'w') as fo:
    for s in range(209913, 209937):
        L = list(K4); random.Random(s).shuffle(L); fo.write(f'{s}\t{"".join(L)}\n')
