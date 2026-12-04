"""Cycle 254 helpers (PREREG254): pure-Python independent scorer + plant builders. Shares nothing with sw254.c except the file formats."""
import math, random
K4 = "OBKRUOXOGHULBSOLIFBBWFLRVQQPRNGKSSOTWTQSJQSSEKZZWATJKLUDIAWINFBNYPVTTMZFPKWGDKZXTJCDIGKUHUAUEKCAR"
CRIB = "EASTNORTHEAST" + "BERLINCLOCK"
POS = list(range(21, 34)) + list(range(63, 74))
NA, NT = 86731, 144
def load(path, n):
    b = open(path, 'rb').read()
    return [list(b[i * 26:(i + 1) * 26]) for i in range(n)]
def alph(AL, TH, i):
    if i < NA: return AL[i]
    if i < NA + NT: return TH[i - NA]
    return list(range(26))
def inv(X):
    r = [0] * 26
    for i, c in enumerate(X): r[c] = i
    return r
def uv(m, X, Y, c, p):
    Xi, Yi = inv(X), (inv(Y) if Y else None)
    return {1: (c, Xi[p]), 2: (c, X[p]), 3: (Xi[c], p), 4: (X[c], p), 5: (Xi[c], Xi[p]), 6: (X[c], X[p]),
            7: (Yi[c] if Y else 0, Xi[p]), 8: (Y[c] if Y else 0, X[p])}[m]
def cell_h(AL, TH, ct, idn, m, k, w):
    """ct: list of 97 ints. idn: alphabet id (maps 1-6) or x*144+y themed (maps 7-8)."""
    if m >= 7: X, Y = alph(AL, TH, NA + idn // 144), alph(AL, TH, NA + idn % 144)
    else: X, Y = alph(AL, TH, idn), None
    h = 0
    for s in range(24):
        u, v = uv(m, X, Y, ct[POS[s]], ord(CRIB[s]) - 65)
        d = (u - v - k) % 26
        d = min(d, 26 - d)
        h += d <= w
    return h
def logtail(w, h, n=24):
    q = (2 * w + 1) / 26
    return -math.log10(sum(math.comb(n, j) * q ** j * (1 - q) ** (n - j) for j in range(h, n + 1)))
def plant(AL, TH, rng, m, wp, nerr=0):
    """Random text with a planted (sigma, map, key shift k, small key e in [-wp, wp]) at all 24 crib seats; nerr seats forced outside the window."""
    if m >= 7: idn = rng.randrange(NT) * 144 + rng.randrange(NT); X, Y = alph(AL, TH, NA + idn // 144), alph(AL, TH, NA + idn % 144)
    else: idn = rng.randrange(NA + NT + 1); X, Y = alph(AL, TH, idn), None
    Xi, Yi = inv(X), (inv(Y) if Y else None)
    k = rng.randrange(26)
    ct = [rng.randrange(26) for _ in range(97)]
    bad = set(rng.sample(range(24), nerr))
    for s in range(24):
        p = ord(CRIB[s]) - 65
        v = {1: Xi[p], 2: X[p], 3: p, 4: p, 5: Xi[p], 6: X[p], 7: Xi[p], 8: X[p]}[m]
        while True:
            e = rng.randint(-wp, wp) if s not in bad else rng.randrange(26)
            u = (v + k + e) % 26
            c = {1: u, 2: u, 3: X[u], 4: Xi[u], 5: X[u], 6: Xi[u], 7: Y[u] if Y else 0, 8: Yi[u] if Y else 0}[m]
            if s in bad:
                d = (u - v - k) % 26; d = min(d, 26 - d)
                if d <= wp: continue
            break
        ct[POS[s]] = c
    return ct, (idn, m, k, wp)
