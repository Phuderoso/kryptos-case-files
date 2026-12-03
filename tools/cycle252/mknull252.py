"""Fresh shuffled nulls (PREREG252): seeds 209838-209843, random.Random(seed).shuffle(list(K4)). Writes nulls252.tsv: seed text sha256.
Timing-smoke text (declared, not a null): seed 209836 -> smoke252.txt."""
import random, hashlib
K4 = open('k4.txt').read().strip(); assert len(K4) == 97
with open('nulls252.tsv', 'w') as fh:
    for s in range(209838, 209844):
        L = list(K4); random.Random(s).shuffle(L); t = ''.join(L)
        fh.write(f"{s}\t{t}\t{hashlib.sha256(t.encode()).hexdigest()}\n")
L = list(K4); random.Random(209836).shuffle(L); assert ''.join(L) == open('smoke252.txt').read().strip()
