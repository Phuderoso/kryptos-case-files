#!/usr/bin/env python3
"""Planted control for hashaudit271.py: a throwaway git repo with one line of each class (OK-DIR, OK-ROOT, MISSING,
MISMATCH-HIST, MISMATCH) must be classified exactly. Usage: python3 tools/cycle271/test_hashaudit271.py"""
import hashlib, os, subprocess, sys, tempfile
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hashaudit271.py')
h = lambda b: hashlib.sha256(b).hexdigest()
with tempfile.TemporaryDirectory() as d:
    g = lambda *a: subprocess.run(['git', '-c', 'user.name=t', '-c', 'user.email=t@t', *a], cwd=d, check=True, capture_output=True)
    g('init', '-q'); os.makedirs(os.path.join(d, 'tools/cycle999'))
    w = lambda p, b: open(os.path.join(d, p), 'wb').write(b)
    w('tools/cycle999/a.py', b'a'); w('tools/cycle999/m.py', b'old'); w('tools/cycle999/x.py', b'x'); w('root.txt', b'r')
    g('add', '-A'); g('commit', '-qm', 'one')
    w('tools/cycle999/m.py', b'new'); w('tools/cycle999/x.py', b'y')
    lines = [f'{h(b"a")}  a.py', f'{h(b"r")}  root.txt', f'{h(b"z")}  out/box_only.bin', f'{h(b"old")}  m.py', f'{h(b"never")}  x.py']
    w('tools/cycle999/HASHES999.txt', ('\n'.join(lines) + '\n').encode())
    g('add', '-A'); g('commit', '-qm', 'two')
    out = subprocess.run([sys.executable, A], cwd=d, capture_output=True, text=True, check=True).stdout.splitlines()
    got = [l.split('\t')[3] for l in out[1:] if not l.startswith('#')]
    want = ['OK-DIR', 'OK-ROOT', 'MISSING', 'MISMATCH-HIST', 'MISMATCH']
    print('control', 'PASS' if got == want else 'FAIL', got)
    sys.exit(0 if got == want else 1)
