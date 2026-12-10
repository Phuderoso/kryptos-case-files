"""Cycle 270 (PREREG270, I-521): the 2,064 corrected K2 word-length windows of case 250, rebuilt and checked, plus plants and nulls.
usage: python3 mk270.py REPO LISTDIR OUTDIR
  keys   : reads data/cycle265/corrected_W.tsv (list, a, family, o, c, dir, hex key) and RE-DERIVES every row with own code from the K1-K3
           word splits of case-file/02-solved-sections.md (K2 asserted equal, letters only, to analysis/k1_k3_decryptions.txt 'K2 (S restored)');
           the source of the typed text is case 02, not keys233.py (I-528). Every row must be byte-equal to the derived row and must contain the
           SEVENTY term (7, not 5). Rows equal to an earlier row or to any window of the published lists in LISTDIR are dropped (reported).
           Writes keys270.bin / keys270.tsv.
  plants : 24 gn217 plants (seed 209979): ids 0-7 direct (alpha.bin), 8-15 bank.bin, 16-23 all.bin (themed144.bin); window, form, X, Y,
           row, dir, ix random; plaintext = 97-letter window of k123_eng.txt with both cribs written in; odd ids carry one wrong crib letter
           (a carved crib seat changed to another letter). Writes plants270.tsv (same columns as plants237.tsv).
           6 quadgram plants (seed 209980): direct, X and Y from themed144.bin, random window and form, English window with cribs. Writes qplants270.tsv.
  nulls  : 6 shuffled-K4 nulls, seeds 209973-209978, random.Random(seed).shuffle(list(K4)). Writes nulls270.tsv: seed text sha256."""
import sys, os, re, random, struct, hashlib
from collections import Counter
REPO, LD, OUT = sys.argv[1:4]; N = 97
os.makedirs(OUT, exist_ok=True)
c02 = open(os.path.join(REPO, 'case-file', '02-solved-sections.md')).read()
outs = re.findall(r"- Output: `([A-Z ?]+)`", c02)
K1 = outs[0].replace('?', ''); K3 = outs[1].replace('?', '')
K2 = re.search(r"- Full plaintext: `([A-Z ?]+)`", c02).group(1).replace('?', '')
an = {l.split(':')[0].strip(): l.split(':', 1)[1].strip() for l in open(os.path.join(REPO, 'analysis', 'k1_k3_decryptions.txt')) if ':' in l}
assert K2.replace(' ', '') == an['K2 (S restored)'].replace('?', ''), 'K2 letters differ from the machine decryption'
assert 'SEVENTY SEVEN DEGREES' in K2 and 'NORTH SEVEN SEVEN' not in K2
lens = {'W2_K2': [len(w) for w in K2.split()], 'W4_K123': [len(w) for w in (K1 + ' ' + K2 + ' ' + K3).split()]}
seventy = {'W2_K2': K2.split().index('SEVENTY'), 'W4_K123': len(K1.split()) + K2.split().index('SEVENTY')}
print('K2 words', len(lens['W2_K2']), 'K1+K2+K3 words', len(lens['W4_K123']), 'SEVENTY at word', seventy)
def derive(a, fam, o, c):
    L = lens[fam]; n = len(L); return bytes((a * ((L[(o + i) % n] + c) % 26)) % 26 for i in range(N))
rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(REPO, 'data', 'cycle265', 'corrected_W.tsv')) if l.strip()]
seen = set()
for fn in sorted(os.listdir(LD)):
    if fn.startswith('keys') and fn.endswith('.bin') and not fn.startswith('keys270'):
        b = open(os.path.join(LD, fn), 'rb').read(); seen.update(b[i:i + N] for i in range(0, len(b), N))
keep, drop, bad, noseven = [], Counter(), 0, 0
tested = set(seen)
for r in rows:
    lst, a, fam, o, c, d, hx = r[0], int(r[1]), r[2], int(r[3]), int(r[4]), r[5], r[6]
    t = bytes.fromhex(hx)
    if derive(a, fam, o, c) != t: bad += 1; continue
    n = len(lens[fam])
    if not any((o + i) % n == seventy[fam] for i in range(N)): noseven += 1
    if t in tested: drop['in_published_list' if t in seen else 'duplicate_in_270'] += 1; continue
    tested.add(t); keep.append((lst, a, fam, o, c, d, t))
assert bad == 0, f'{bad} rows differ from the independent derivation'
open(os.path.join(OUT, 'keys270.bin'), 'wb').write(b''.join(k[-1] for k in keep))
with open(os.path.join(OUT, 'keys270.tsv'), 'w') as fh:
    for k in keep: fh.write('\t'.join(map(str, k[:6])) + '\n')
const = sum(1 for k in keep if len(set(k[-1][p] for p in list(range(21, 34)) + list(range(63, 74)))) == 1)
print('rows', len(rows), 'derivation mismatches', bad, 'rows not reaching SEVENTY', noseven, 'dropped', dict(drop), 'kept', len(keep),
      'constant-on-crib-seats', const, 'sha256', hashlib.sha256(b''.join(k[-1] for k in keep)).hexdigest())
print('kept by (list, family)', dict(Counter((k[0], k[2]) for k in keep)))
# ---------------- plants ----------------
def rec(fn, n): b = open(os.path.join(LD, fn), 'rb').read(); return [b[i:i + n] for i in range(0, len(b), n)]
AL, TH = rec('alpha.bin', 26), rec('themed144.bin', 26); K = [k[-1] for k in keep]
eng = ''.join(ch for ch in open(os.path.join(REPO, 'tools', 'cycle232', 'k123_eng.txt')).read().upper() if ch.isalpha())
POS = list(range(21, 34)) + list(range(63, 74)); CR = 'EASTNORTHEAST' + 'BERLINCLOCK'
def enc(pt, w, f, X, Y, cp, ix):
    xinv = [0] * 26
    for i, v in enumerate(X): xinv[v] = i
    ct = [None] * N
    for i in range(N):
        k = K[w][i] if ix == 0 else K[w][cp[i]]; xx = xinv[ord(pt[i]) - 65]
        yy = (xx + k) % 26 if f == 0 else (xx - k) % 26 if f == 1 else (k - xx) % 26
        ct[cp[i]] = chr(65 + Y[yy])
    return ct
def eng_window(R):
    s0 = R.randrange(len(eng) - N); pt = list(eng[s0:s0 + N])
    for p, ch in zip(POS, CR): pt[p] = ch
    return ''.join(pt)
R = random.Random(209979); out = []
for pid in range(24):
    scope = 'direct' if pid < 8 else 'bank' if pid < 16 else 'all'
    pt = eng_window(R); w = R.randrange(len(K)); f = R.randrange(3)
    if scope == 'direct':
        A = AL; x, y = R.randrange(len(A)), R.randrange(len(A)); qi, dr, ix = -1, 0, 0; cp = list(range(N))
    else:
        A = TH; x, y = R.randrange(len(A)), R.randrange(len(A))
        pb = open(os.path.join(LD, scope + '.bin'), 'rb').read(); nrow = len(pb) // 194; qi = R.randrange(nrow); dr = R.randrange(2); ix = R.randrange(2)
        P = list(struct.unpack('<97h', pb[qi * 194:(qi + 1) * 194])); inv = [0] * N
        for i, v in enumerate(P): inv[v] = i
        cp = P if dr == 0 else inv
    ct = enc(pt, w, f, A[x], A[y], cp, ix); seat = -1
    if pid % 2 == 1:
        seat = R.randrange(24); c0 = cp[POS[seat]]; old = ct[c0]
        ct[c0] = R.choice([ch for ch in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ' if ch != old])
    out.append((pid, scope, ''.join(ct), qi, dr, ix, x, y, f, w, seat, pt))
with open(os.path.join(OUT, 'plants270.tsv'), 'w') as fh:
    for o_ in out: fh.write('\t'.join(map(str, o_)) + '\n')
R = random.Random(209980); qout = []
for pid in range(6):
    pt = eng_window(R); w = R.randrange(len(K)); f = R.randrange(3); x, y = R.randrange(len(TH)), R.randrange(len(TH))
    qout.append((f'Q{pid}', ''.join(enc(pt, w, f, TH[x], TH[y], list(range(N)), 0)), x, y, f, w, pt))
with open(os.path.join(OUT, 'qplants270.tsv'), 'w') as fh:
    for o_ in qout: fh.write('\t'.join(map(str, o_)) + '\n')
K4 = open(os.path.join(REPO, 'data', 'k4.txt')).read().strip(); assert len(K4) == N
with open(os.path.join(OUT, 'nulls270.tsv'), 'w') as fh:
    for s in range(209973, 209979):
        L = list(K4); random.Random(s).shuffle(L); t = ''.join(L); fh.write(f"{s}\t{t}\t{hashlib.sha256(t.encode()).hexdigest()}\n")
print('plants 24 (seed 209979), quadgram plants 6 (seed 209980), nulls 6 (209973-209978)')
