#!/usr/bin/env python3
"""Cycle 271 audit (I-549, failing HASHES*.txt lists). Read-only: classifies every hash line of every HASHES*.txt in the repo.
Usage, at repo root: python3 tools/cycle271/hashaudit271.py > data/cycle271/hashaudit271.tsv
Classes: OK-DIR (file next to the list matches), OK-ROOT (path is repo-relative and matches), MISSING (no such file in the tree:
box-only output listed by mistake), MISMATCH-HIST (current file differs but some committed version of it matched: amended later),
MISMATCH (no committed version ever matched). Path resolution tries the list's directory, then the repo root, then
tools/cycleNNN and data/cycleNNN of the same cycle."""
import hashlib, os, re, subprocess, sys
ROOT = os.getcwd()
def sha(b): return hashlib.sha256(b).hexdigest()
def git(*a): return subprocess.run(['git', *a], capture_output=True, cwd=ROOT).stdout
lists = sorted(p for p in git('ls-files').decode().split('\n') if re.search(r'(^|/)HASHES[^/]*\.txt$', p))
print('list\tline\tpath\tclass\tdetail')
tot = {}
for L in lists:
    d = os.path.dirname(L); m = re.search(r'cycle(\d+)', L); cyc = m.group(1) if m else ''
    for i, line in enumerate(open(os.path.join(ROOT, L), encoding='utf-8', errors='replace'), 1):
        mm = re.match(r'^([0-9a-f]{64})\s+\*?(\S.*?)\s*$', line)
        if not mm: continue
        h, p = mm.groups()
        cands = [os.path.normpath(os.path.join(d, p)), os.path.normpath(p)]
        if cyc: cands += [f'tools/cycle{cyc}/{os.path.basename(p)}', f'data/cycle{cyc}/{os.path.basename(p)}']
        seen = []; cls = None; det = ''
        for k, c in enumerate(cands):
            if c in seen: continue
            seen.append(c)
            fp = os.path.join(ROOT, c)
            if os.path.isfile(fp):
                if sha(open(fp, 'rb').read()) == h:
                    cls = 'OK-DIR' if k == 0 else 'OK-ROOT'; det = c; break
                if cls is None: cls = 'MISMATCH'; det = c
        if cls == 'MISMATCH':
            for c in git('log', '--format=%h', '--', det).decode().split():
                if sha(git('show', f'{c}:{det}')) == h: cls = 'MISMATCH-HIST'; det = f'{det} matched at {c}'; break
        if cls is None: cls = 'MISSING'; det = 'not in tree'
        tot[cls] = tot.get(cls, 0) + 1
        print(f'{L}\t{i}\t{p}\t{cls}\t{det}')
print('# totals ' + ' '.join(f'{k}={v}' for k, v in sorted(tot.items())) + f' lists={len(lists)}')
