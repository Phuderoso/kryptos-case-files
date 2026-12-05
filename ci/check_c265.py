#!/usr/bin/env python3
"""CI for cycle 265 / case 250 (audit, value audit of keys234 / keys236 / keys239 and keys233 W rows): reruns
tools/cycle265/val265.py unchanged in CI mode (no frozen bins: it compares its independent rebuild with the committed per-row
digests data/cycle265/digest_*.txt). The coverage cross-check (needs all published bins) is hash only.
Prints the tool's log, which must equal data/cycle265/ci265_ref.txt."""
import os, subprocess, sys, tempfile
R = sys.argv[1]; W = tempfile.mkdtemp()
subprocess.run([sys.executable, os.path.join(R, 'tools', 'cycle265', 'val265.py'), R, W], check=True, stdout=subprocess.DEVNULL)
sys.stdout.write(open(os.path.join(W, 'val265.txt')).read())
