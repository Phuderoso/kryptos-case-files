#!/usr/bin/env python3
"""CI (reduced) for cycle 270 / case 253 (I-521, the corrected K2 word-length windows): (1) re-derives the 2,064 windows of keys270.bin from
data/cycle265/corrected_W.tsv and the case 02 word splits (own code; sha256 must equal the registered one); (2) regenerates the 6 nulls;
(3) compiles tools/cycle217/gn217.c (unchanged) and tools/cycle270/qg270.c; reruns K4 direct at full scale (alpha.bin from data/cycle255/support)
and the 8 direct plants on their slices (planted X, Y, form, window must be an H line); (4) Part Q on K4 (summary and best-agreement lines) and on
quadgram plant Q0 (top-1 must be the planted text). bank.bin / all.bin are not in the repo: those scopes are hash only (data/cycle270/SHA256SUMS.raw).
Output must equal data/cycle270/ci270_ref.txt."""
import os, re, sys, gzip, hashlib, random, subprocess, tempfile
R = os.path.abspath(sys.argv[1]); T = os.path.join(R, 'tools', 'cycle270'); W = tempfile.mkdtemp(); N = 97
c02 = open(os.path.join(R, 'case-file', '02-solved-sections.md')).read()
outs = re.findall(r"- Output: `([A-Z ?]+)`", c02); K1, K3 = outs[0].replace('?', ''), outs[1].replace('?', '')
K2 = re.search(r"- Full plaintext: `([A-Z ?]+)`", c02).group(1).replace('?', '')
L = {'W2_K2': [len(w) for w in K2.split()], 'W4_K123': [len(w) for w in (K1 + ' ' + K2 + ' ' + K3).split()]}
keys = b''
for l in open(os.path.join(R, 'data', 'cycle265', 'corrected_W.tsv')):
    p = l.rstrip('\n').split('\t'); a, fam, o, c = int(p[1]), p[2], int(p[3]), int(p[4]); s = L[fam]
    t = bytes((a * ((s[(o + i) % len(s)] + c) % 26)) % 26 for i in range(N)); assert t.hex() == p[6]; keys += t
print('keys270', len(keys) // N, hashlib.sha256(keys).hexdigest())
open(os.path.join(W, 'keys270.bin'), 'wb').write(keys)
k4 = open(os.path.join(R, 'data', 'k4.txt')).read().strip(); nl = []
for s in range(209973, 209979):
    x = list(k4); random.Random(s).shuffle(x); t = ''.join(x); nl.append(f"{s}\t{t}\t{hashlib.sha256(t.encode()).hexdigest()}\n")
print('nulls identical', ''.join(nl) == open(os.path.join(T, 'nulls270.tsv')).read())
open(os.path.join(W, 'alpha.bin'), 'wb').write(gzip.open(os.path.join(R, 'data', 'cycle255', 'support', 'alpha.bin.gz')).read())
for src, dst in ((os.path.join(R, 'data', 'cycle264', 'scopes', 'themed144.bin'), 'themed144.bin'), (os.path.join(R, 'data', 'support', 'qg.bin'), 'qg.bin')):
    open(os.path.join(W, dst), 'wb').write(open(src, 'rb').read())
subprocess.check_call(['gcc', '-O2', '-w', '-fopenmp', '-o', os.path.join(W, 'gn217'), os.path.join(R, 'tools', 'cycle217', 'gn217.c')])
subprocess.check_call(['gcc', '-O2', '-w', '-fopenmp', '-o', os.path.join(W, 'qg270'), os.path.join(T, 'qg270.c')])
env = dict(os.environ, OMP_NUM_THREADS='4')
def gn(ct, rs, ro): return subprocess.run(['./gn217', ct, 'x', 'alpha.bin', 'alpha.bin', 'keys270.bin', str(rs), str(ro), '100000'], cwd=W, capture_output=True, text=True, env=env, check=True).stdout
def qg(ct): return subprocess.run(['./qg270', ct, 'themed144.bin', 'keys270.bin', 'qg.bin', '-4.60'], cwd=W, capture_output=True, text=True, env=env, check=True).stdout
print('K4 direct', [l for l in gn(k4, 1, 0).splitlines() if l.startswith('T ')][0])
rec = 0
for l in open(os.path.join(T, 'plants270.tsv')):
    p = l.rstrip('\n').split('\t')
    if p[1] != 'direct': continue
    want = f"X={p[6]} Y={p[7]} form={p[8]} w={p[9]} "
    rec += any(h.startswith('H ') and want in h for h in gn(p[2], 1000, int(p[7]) % 1000).splitlines())
print('direct plants recovered', rec, 'of 8')
o = qg(k4); print('K4 Q', [l for l in o.splitlines() if l.startswith('S ')][0], '|', [l for l in o.splitlines() if l.startswith('A ')][0])
q = open(os.path.join(T, 'qplants270.tsv')).readline().rstrip('\n').split('\t'); o = qg(q[1])
print('Q0 top-1 is planted', [l for l in o.splitlines() if l.startswith('B ')][0].split()[-1] == q[6])
