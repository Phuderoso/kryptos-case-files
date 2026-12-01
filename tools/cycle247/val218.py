"""Cycle 247 T4 (PREREG247, I-394 keys218 part): value audit of keys218.bin from its index keys218.tsv with code written
from the prose definition (PREREG218 / keys218.py docstring), without importing keys218.py or mpmath.
Long constants by pure integer arithmetic: pi (Machin), e (factorial series), sqrt2/3/5 and phi (math.isqrt), ln 2
(atanh series 2*atanh(1/3)); 'first 900 digits' = integer part then fraction digits (so ln 2 starts '0693...').
Named strings re-typed from the docstring; short digit streams re-typed from the case 203 / I-304 dates:
K2 38 57 6.5 N 77 8 44 W; dedication 3 Nov 1990; Berlin Wall 9 Nov 1989; Tut's tomb 26 Nov 1922; tomb steps 4 Nov 1922.
Family rules: B byte mod 26; N hex nibble; NP (16a+b) mod 26 at every nibble offset; D2 / D3 decimal ASCII codes as one
digit string read 2 / 3 at a time mod 26; T3 three digits mod 26 plus shift s; cyclic windows wrap (index mod length).
Planted wrong-term control: 40 random rows (seed 209821) get one value changed; all 40 must be flagged."""
import sys, math, random, hashlib
G = 30  # guard digits
def machin(n):
    S = 10 ** (n + G)
    def at(x):
        t = S // x; s = t; k = 1; x2 = x * x; sg = -1
        while t: t //= x2; s += sg * (t // (2 * k + 1)); k += 1; sg = -sg
        return s
    return 4 * (4 * at(5) - at(239))
def e_(n):
    S = 10 ** (n + G); t = S; s = 0; k = 0
    while t: s += t; k += 1; t //= k
    return s
def ln2(n):
    S = 10 ** (n + G); t = S // 3; s = 0; k = 0
    while t: s += t // (2 * k + 1); k += 1; t //= 9
    return 2 * s
def sq(a, n): return math.isqrt(a * 10 ** (2 * (n + G)))
def digs(v, n):  # v = value * 10**(n+G) ; integer part then fraction digits, first 900
    ip = v // 10 ** (n + G); fr = str(v % 10 ** (n + G)).zfill(n + G)
    return (str(ip) + fr)[:900]
N = 905
LONG = {'pi': digs(machin(N), N), 'e': digs(e_(N), N), 'sqrt2': digs(sq(2, N), N), 'sqrt3': digs(sq(3, N), N),
        'sqrt5': digs(sq(5, N), N), 'phi': digs((10 ** (N + G) + sq(5, N)) // 2, N), 'ln2': digs(ln2(N), N)}
SHORT = {'K2coord_raw': '38' '57' '65' '77' '8' '44', 'K2coord_pad': '38' '57' '06' '5' '077' '08' '44', 'K2lat': '385765', 'K2lon': '77844',
         'ded_mdy': '11031990', 'ded_dmy': '03111990', 'ded_ymd': '19901103', 'ded_short': '1131990',
         'wall_mdy': '11091989', 'wall_dmy': '09111989', 'wall_ymd': '19891109', 'wall_short': '1191989',
         'tomb_mdy': '11261922', 'tomb_dmy': '26111922', 'tomb_ymd': '19221126', 'steps_mdy': '11041922', 'steps_dmy': '04111922',
         'y1986': '1986', 'y1989': '1989', 'y1990': '1990', 'y1922': '1922', 'y1986_1989': '1986' '1989'}
def cyc(vals, g, base, off, s):
    L = len(vals); out = []
    for t in range(97):
        x = 0
        for j in range(g): x = x * base + vals[(off + g * t + j) % L]
        out.append((x + s) % 26)
    return out
def row(fam, src, off, s):
    if fam == 'T3':
        if src in LONG:
            d = [int(c) for c in LONG[src]]; return [(100 * d[off + 3 * t] + 10 * d[off + 3 * t + 1] + d[off + 3 * t + 2] + s) % 26 for t in range(97)]
        return cyc([int(c) for c in SHORT[src]], 3, 10, off, s)
    case, w = src.split(':', 1); w = w if case == 'U' else w.lower(); b = list(w.encode('ascii'))
    if fam == 'B': return cyc(b, 1, 256, off, s)
    nib = [int(h, 16) for h in w.encode('ascii').hex()]
    if fam == 'N': return cyc(nib, 1, 16, off, s)
    if fam == 'NP': return cyc(nib, 2, 16, off, s)
    dd = [int(c) for c in ''.join(str(x) for x in b)]
    return cyc(dd, 2 if fam == 'D2' else 3, 10, off, s)
if __name__ == "__main__":
    binf, tsv = sys.argv[1], sys.argv[2]; raw = open(binf, 'rb').read()
    rows = [raw[i:i + 97] for i in range(0, len(raw), 97)]
    idx = [l.rstrip('\n').split('\t') for l in open(tsv)][1:]
    print(f"keys218.bin sha256 {hashlib.sha256(raw).hexdigest()} rows {len(rows)} tsv rows {len(idx)}")
    print("pi head", LONG['pi'][:12], "e", LONG['e'][:8], "ln2", LONG['ln2'][:8], "phi", LONG['phi'][:8])
    bad = []; fam_n = {}
    for (i, fam, src, off, s, c), r in zip(idx, rows):
        v = bytes(row(fam, src, int(off), int(s))); fam_n[fam] = fam_n.get(fam, 0) + 1
        if v != r: bad.append((i, fam, src, off, s))
    print("families", fam_n, "mismatches", len(bad))
    for b in bad[:20]: print("  MISMATCH", b)
    # alternative reading for ln2 (no leading 0): how many ln2 rows would then differ
    alt = LONG['ln2']; LONG['ln2'] = (alt[1:] + '0')[:900]
    nalt = sum(bytes(row(fam, src, int(off), int(s))) != r for (i, fam, src, off, s, c), r in zip(idx, rows) if src == 'ln2')
    LONG['ln2'] = alt; print("ln2 rows differing under the no-leading-zero reading:", nalt, "of", sum(x[2] == 'ln2' for x in idx))
    # hand windows written from the prose (first 10 values), printed for readers
    for fam, src, off, s in (('B', 'U:KRYPTOS', 0, 0), ('D2', 'U:KRYPTOS', 0, 0), ('T3', 'pi', 0, 0), ('T3', 'ded_mdy', 0, -1)):
        print("hand", fam, src, off, s, row(fam, src, off, s)[:10])
    rng = random.Random(209821); flagged = 0
    for t in range(40):
        j = rng.randrange(len(rows)); pos = rng.randrange(97); r = bytearray(rows[j]); r[pos] = (r[pos] + 1 + rng.randrange(25)) % 26
        i, fam, src, off, s, c = idx[j]; flagged += bytes(row(fam, src, int(off), int(s))) != bytes(r)
    print("planted wrong-term control flagged", flagged, "/ 40")
