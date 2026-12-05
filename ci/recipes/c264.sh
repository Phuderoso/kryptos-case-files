#!/usr/bin/env bash
# Registered repro of cycle 264 (case 249, PREREG264): REDUCED subset (~10-30 s, python3 + gcc with OpenMP). Part E on the 14 spaced
# carved texts only (the Carter / Smith books and qg27.bin are support, not in the repo): K4 totals through the 4 scopes and the 8
# carved-source exact plants. Part H27, the book texts, the nulls and gate T are hash only (data/cycle264/SHA256SUMS).
set -euo pipefail
R="$(git rev-parse --show-toplevel)"
W="$(mktemp -d)"
python3 "$R/ci/check_c264.py" "$R" > "$W/ci264.txt"
diff "$W/ci264.txt" "$R/data/cycle264/ci264_ref.txt"
echo "c264 OK (REDUCED): Part E on the carved texts (K4 0/0, 8 carved-source plants found). Books, Part H27 and nulls not rerun."
