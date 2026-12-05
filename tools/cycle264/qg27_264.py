"""Cycle 264 (PREREG264): 27-symbol (A-Z + '_' word space) quadgram table for Part H27.
Training corpus = the two spaced books of texts264.txt (carter1 + smith, forward only, cyclic wrap not used).
Score = log10(count / total) for seen quadgrams, floor log10(0.01 / total) for unseen. Writes qg27.bin (27^4 float32, index base 27, '_' = 26)."""
import numpy as np, math
T = dict(l.rstrip("\n").split("\t") for l in open("texts264.txt"))
cnt = np.zeros(27**4, dtype=np.float64)
for n in ("carter1", "smith"):
    a = np.array([26 if ch == "_" else ord(ch) - 65 for ch in T[n].rstrip("_")], dtype=np.int64)
    idx = ((a[:-3] * 27 + a[1:-2]) * 27 + a[2:-1]) * 27 + a[3:]
    np.add.at(cnt, idx, 1)
tot = cnt.sum(); fl = math.log10(0.01 / tot)
q = np.where(cnt > 0, np.log10(np.maximum(cnt, 1e-300) / tot), fl).astype(np.float32)
q.tofile("qg27.bin")
print("total", int(tot), "distinct", int((cnt > 0).sum()), "floor", round(fl, 4))
