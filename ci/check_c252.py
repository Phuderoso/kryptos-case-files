#!/usr/bin/env python3
"""CI fixture for cycle 252 (case 237), no support banks needed: builds a small synthetic scope (40 decimation rows i -> a*i + b mod 97,
the A-Z and KRYPTOS-keyed alphabets, the first 2,000 rest252 windows), plants one Beaufort message (row 7, dir 1, ix 1, X KRYPTOS,
Y A-Z, window 123) from the K1-K3 English text (offset 500, cribs written in), and writes fx_perm.bin fx_alpha.bin fx_keys.bin fx_ct.txt.
No random numbers. Then the recipe runs gn252 and gn217 and requires identical sorted outputs containing the planted cell (gate E)."""
import struct, sys
N = 97
K = open(sys.argv[1], 'rb').read()[:2000 * N]; eng = ''.join(c for c in open(sys.argv[2]).read().upper() if c.isalpha())
AZ = list(range(26)); kw = []
for c in 'KRYPTOS' + 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
    v = ord(c) - 65
    if v not in kw: kw.append(v)
open('fx_alpha.bin', 'wb').write(bytes(AZ) + bytes(kw))
rows = [[(a * i + b) % N for i in range(N)] for a, b in [(a, (3 * a) % N) for a in range(1, 41)]]
open('fx_perm.bin', 'wb').write(b''.join(struct.pack('<97h', *r) for r in rows))
open('fx_keys.bin', 'wb').write(K)
POS = list(range(21, 34)) + list(range(63, 74)); CR = 'EASTNORTHEAST' + 'BERLINCLOCK'
pt = list(eng[500:500 + N])
for p, c in zip(POS, CR): pt[p] = c
P = rows[7]; inv = [0] * N
for i, v in enumerate(P): inv[v] = i
cp = inv; X, Y = kw, AZ; xinv = [0] * 26
for i, v in enumerate(X): xinv[v] = i
w = 123; ct = [None] * N
for i in range(N):
    k = K[w * N + cp[i]]; xx = xinv[ord(pt[i]) - 65]; ct[cp[i]] = chr(65 + Y[(k - xx) % 26])
open('fx_ct.txt', 'w').write(''.join(ct))
print('H perm=7 dir=1 ix=1 X=1 Y=0 form=2 w=123 agree=24')
