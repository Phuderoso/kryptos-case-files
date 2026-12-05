"""Gate T (PREREG264): pure-Python recount, independent of rk264.c. For every output file: every S line is re-derived
(viol, errseat from the text at the stated offset) and the top 5 H lines are re-scored (implied 24 symbols from the
stated config, qg27.bin). Prints mismatches; exit 0 always. Usage: python3 check264.py [dir=out] [ct-override-for-negative-test]"""
import sys, os, struct, array
from m242 import POS, CR, keyof, rec, inv
d = sys.argv[1] if len(sys.argv) > 1 else 'out'; override = sys.argv[2] if len(sys.argv) > 2 else None
AL, TH, AK = rec('alpha.bin'), rec('themed144.bin'), rec('azka.bin')
SC = {'S1': (AL, AL), 'S2': (TH, TH), 'S3a': (AL, AK), 'S3b': (AK, AL)}
T = {}
for l in open('texts264.txt'):
    n, t = l.rstrip('\n').split('\t'); T[n] = [26 if ch == '_' else ord(ch) - 65 for ch in t]
Q = array.array('f'); Q.frombytes(open('qg27.bin', 'rb').read())
cts = {'K4': open('k4.txt').read().strip()}
for l in open('plants264.tsv'): r = l.rstrip('\n').split('\t'); cts['P' + r[0]] = r[-1]
for l in open('nulls264.tsv'): s, ct = l.split(); cts['N' + s] = ct
AZ = list(range(26))
def implied(ct, XA, YA, g, f, x, y, M, nb):
    X, Y = XA[x], YA[y]; xi, yi = inv(X), inv(Y); Ma = X if M == 0 else Y if M == 1 else AZ
    out = []
    for j, q in enumerate(POS):
        k = keyof(g, f, xi[ord(CR[j]) - 65], yi[ord(ct[q]) - 65])
        out.append((26 if k == 26 else Ma[k]) if nb == 0 else (26 if k == 0 else Ma[k - 1]))
    return out
def score(L):
    s = 0.0
    for a, b in ((0, 13), (13, 24)):
        for j in range(a, b - 3): s += Q[((L[j] * 27 + L[j + 1]) * 27 + L[j + 2]) * 27 + L[j + 3]]
    return s / 18
ns = nh = bad = 0
for name in sorted(os.listdir(d)):
    ct = override or cts[name]
    for sc, (XA, YA) in SC.items():
        hn = 0
        for l in open(f'{d}/{name}/{sc}.txt'):
            p = l.split()
            if p[0] == 'S':
                g, f, x, y, M, nb = map(int, p[1:7]); tx, o, viol, es = p[7], int(p[8]), int(p[9]), int(p[10])
                L = implied(ct, XA, YA, g, f, x, y, M, nb); TT = T[tx]; n = len(TT)
                mis = [j for j, q in enumerate(POS) if TT[(o + q) % n] != L[j]]
                ok = len(mis) == viol and (es == -1 if viol == 0 else mis == [es]); ns += 1
                if not ok: bad += 1; print('S mismatch', name, sc, l.strip(), mis)
            elif p[0] == 'H' and hn < 5:
                hn += 1; g, f, x, y, M, nb = map(int, p[2:8])
                L = implied(ct, XA, YA, g, f, x, y, M, nb); fr = ''.join('_' if v == 26 else chr(65 + v) for v in L)
                ok = abs(score(L) - float(p[1])) < 1e-4 and fr == p[8] + p[9]; nh += 1
                if not ok: bad += 1; print('H mismatch', name, sc, l.strip(), round(score(L), 5), fr)
print(f'gate T: S lines {ns}, H lines {nh}, mismatches {bad}')
