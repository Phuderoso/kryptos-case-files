#!/usr/bin/env bash
# Registered repro of cycle 272 (case 254, PREREG272): REDUCED subset (~15 s, python3 + numpy + gcc (scipy optional: without it the MILP recount is skipped) with OpenMP, no support bank).
# Runs the fast controls (6 MILP recounts, 200 planted random-permutation alphabet texts, dominance over the case 248 keyword alphabets)
# and K4's 208 relaxed loads on the identity frame (--k4 explicit), which must equal data/cycle272/ci272_ref.txt. The all-frames scan,
# the shuffles and the full controls need perms97.bin (not in the repo): committed outputs in data/cycle272/.
set -euo pipefail
R="$(git rev-parse --show-toplevel)"
W="$(mktemp -d)"
cd "$W"
python3 "$R/tools/cycle272/afb272.py" testfast > "$W/test272.txt"
python3 "$R/tools/cycle272/afb272.py" direct --k4 > "$W/ci272.txt"
diff "$W/ci272.txt" "$R/data/cycle272/ci272_ref.txt"
echo "c272 OK (REDUCED): fast controls pass, K4 identity-frame relaxed loads identical."
