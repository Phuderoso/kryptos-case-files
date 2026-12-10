#!/usr/bin/env bash
# Registered repro of cycle 266 (case 251, PREREG266): REDUCED subset (~10-30 s, python3 + gcc with OpenMP). K4 direct census
# L 2-6 (strict / one-error), the 16 direct plants' true primers, a Python recount of 300 L 6 primers and the replay of the
# deep-stage texts. Frames (bank.bin / all.bin), L 7-8, the annealer runs and the nulls are hash only (data/cycle266/SHA256SUMS.raw; committed files in data/cycle266/SHA256SUMS).
set -euo pipefail
R="$(git rev-parse --show-toplevel)"
W="$(mktemp -d)"
python3 "$R/ci/check_c266.py" "$R" > "$W/ci266.txt"
diff "$W/ci266.txt" "$R/data/cycle266/ci266_ref.txt"
echo "c266 OK (REDUCED): K4 direct census L 2-6 (0/0/3/39/412 strict), 16/16 plant primers, recount 0 mismatches, replay 0 failures."
