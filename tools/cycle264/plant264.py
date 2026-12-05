"""Gate plants (PREREG264, seed 209937). 20 plants; plaintext = 97-letter K1-K3 English window (k123_eng.txt) with cribs written in.
Scopes by id % 10 as cycle 243: 0-3 S1 (X = Y from alpha.bin), 4-6 S2 (themed144.bin), 7-9 S3 (one side alpha.bin, other AZ or KA).
g = id % 2, form random, map M random among the maps rk264 keeps, numbering n random (0: space = 26, 1: space = 0, letters +1).
ids 0-9  (gate E): key = a spaced running key from texts264.txt (random text, random offset, cyclic); re-drawn until at least
          one crib seat's key symbol is the space. ids 1,3,5,7,9 carry one wrong carved letter at a crib seat (anchor A, anchor B,
          rest of EASTNORTHEAST, rest of BERLINCLOCK, any seat).
ids 10-19 (gate H): key = H. G. Wells, The Time Machine (Gutenberg #35, tm35.txt) spaced with the rktexts264 cleaning, random offset.
Every plant re-drawn until no ciphertext cell is 26 (not carvable). Writes plants264.tsv:
id scope x y g f M n keysrc offset errseat ct"""
import random
from m242 import *
from rktexts264 import clean
R = random.Random(209937)
AL, TH = rec('alpha.bin'), rec('themed144.bin')
eng = ''.join(ch for ch in open('k123_eng.txt').read().upper() if ch.isalpha())
TXT = [l.rstrip('\n').split('\t') for l in open('texts264.txt') if l.strip()]
tm = open('tm35.txt', encoding='utf-8').read(); tm = tm[tm.find('*** START'):tm.find('*** END')]; tm = tm[tm.find('\n'):]
TM = clean(tm) + '_'
AZ = list(range(26))
def keep_maps(X, Y, s1):
    ms = [0] if s1 else [0, 1]
    if not s1 and Y == X: ms = [0]
    if AZ != X and AZ != Y: ms.append(2)
    return ms
def cell(sym, mi, n):
    if n == 0: return 26 if sym == '_' else mi[ord(sym) - 65]
    return 0 if sym == '_' else mi[ord(sym) - 65] + 1
out = []
for pid in range(20):
    r10 = pid % 10; g = pid % 2; f = R.randrange(3); n = R.randrange(2)
    while True:
        if r10 < 4: scope = 'S1'; x = y = R.randrange(len(AL)); X = Y = AL[x]
        elif r10 < 7: scope = 'S2'; x, y = R.randrange(len(TH)), R.randrange(len(TH)); X, Y = TH[x], TH[y]
        else:
            scope = 'S3'
            if R.random() < 0.5: x, y = R.randrange(len(AL)), R.randrange(2)
            else: x, y = R.randrange(2), R.randrange(len(AL))
            X, Y = AL[x], AL[y]
        M = R.choice(keep_maps(X, Y, scope == 'S1'))
        Ma = X if M == 0 else Y if M == 1 else AZ
        mi = inv(Ma); xi = inv(X)
        if pid < 10: name, T = R.choice(TXT)
        else: name, T = 'timemachine35', TM
        ok = False
        for tries in range(3000):
            o = R.randrange(len(T)); s0 = R.randrange(len(eng) - N); pt = list(eng[s0:s0 + N])
            for j, q in enumerate(POS): pt[q] = CR[j]
            if pid < 10 and not any(T[(o + q) % len(T)] == '_' for q in POS): continue
            c = []
            for i in range(N):
                v = enc(g, f, xi[ord(pt[i]) - 65], cell(T[(o + i) % len(T)], mi, n))
                if v == 26: break
                c.append(v)
            if len(c) == N: ok = True; break
        if ok: break
    ct = [chr(65 + Y[v]) for v in c]; es = -1
    if pid < 10 and pid % 2 == 1:
        es = {1: R.randrange(0, 4), 3: R.randrange(13, 17), 5: R.randrange(4, 13), 7: R.randrange(17, 24), 9: R.randrange(24)}[pid]
        q = POS[es]; ct[q] = R.choice([ch for ch in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ' if ch != ct[q]])
    out.append((pid, scope, x, y, g, f, M, n, name, o, es, ''.join(ct)))
with open('plants264.tsv', 'w') as fo:
    for r in out: fo.write('\t'.join(map(str, r)) + '\n')
for r in out: print(' '.join(map(str, r[:11])))
