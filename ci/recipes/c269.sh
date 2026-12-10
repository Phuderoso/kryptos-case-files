#!/usr/bin/env bash
# Registered repro of cycle 269 (case 252, PREREG269): REDUCED subset (~15 s, python3 + gcc with OpenMP). K4 census of the fold-partner family
# (4,471,584 configurations, strict / one-wrong / determined counts), 3 nulls, the 26 plants and a 300-config Python recount. Quadgram statistics,
# the 20 nulls' full output and qg.bin are hash only (data/cycle269/SHA256SUMS.raw; committed files in data/cycle269/SHA256SUMS).
set -euo pipefail
R="$(git rev-parse --show-toplevel)"
W="$(mktemp -d)"
python3 "$R/ci/check_c269.py" "$R" > "$W/ci269.txt"
diff "$W/ci269.txt" "$R/data/cycle269/ci269_ref.txt"
echo "c269 OK (REDUCED): K4 0 strict / 0 one-wrong in 4,471,584 configurations, 3 nulls 0, 26/26 plants recovered, recount 0 mismatches."
