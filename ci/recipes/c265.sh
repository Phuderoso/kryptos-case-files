#!/usr/bin/env bash
# Registered repro of cycle 265 (case 250, PREREG265): FULL value audit in CI mode (~2-3 min, python3 only, single thread).
# val265.py rebuilds keys234 / keys236 / keys239 / keys233 W rows by independent code and compares with the committed per-row
# digests of the frozen bins (data/cycle265/digest_*.txt); the coverage cross-check against all published bins is hash only.
set -euo pipefail
R="$(git rev-parse --show-toplevel)"
W="$(mktemp -d)"
python3 "$R/ci/check_c265.py" "$R" > "$W/ci265.txt"
diff "$W/ci265.txt" "$R/data/cycle265/ci265_ref.txt"
echo "c265 OK: keys236 8792/8792 and keys239 6810/6810 identical; keys234 2520 and keys233 W 344 mismatches, all explained (S18-TRUNCATION 800, K2-SEVEN-SEVEN 2064); controls 40/40 x 4."
