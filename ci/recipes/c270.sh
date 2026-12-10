#!/usr/bin/env bash
# Registered repro of cycle 270 (case 253, PREREG270): REDUCED subset (~30-60 s, python3 + gcc with OpenMP). Re-derives the 2,064 corrected K2
# word-length windows (keys270.bin sha256), regenerates the 6 nulls, reruns K4 direct (gn217, unchanged, alpha.bin from data/cycle255/support),
# the 8 direct plants, and Part Q (qg270) on K4 and on plant Q0. bank / all.bin scopes, the 6 nulls' searches and the 16 family plants need
# bank.bin / all.bin (not in the repo): hash only (data/cycle270/SHA256SUMS.raw; committed outputs in data/cycle270/).
set -euo pipefail
R="$(git rev-parse --show-toplevel)"
W="$(mktemp -d)"
python3 "$R/ci/check_c270.py" "$R" > "$W/ci270.txt"
diff "$W/ci270.txt" "$R/data/cycle270/ci270_ref.txt"
echo "c270 OK (REDUCED): keys270 re-derived, nulls identical, K4 direct 0 hits, 8/8 direct plants, Part Q K4 below T*, Q0 recovered."
