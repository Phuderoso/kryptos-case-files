"""Fresh shuffled nulls (PREREG251): seeds 209829-209834, random.Random(seed).shuffle(list(K4)). Writes nulls251.tsv: seed text sha256"""
import random, hashlib
K4 = open('k4.txt').read().strip()
with open('nulls251.tsv', 'w') as fh:
    for s in range(209829, 209835):
        L = list(K4); random.Random(s).shuffle(L); t = ''.join(L)
        fh.write(f"{s}\t{t}\t{hashlib.sha256(t.encode()).hexdigest()}\n")
