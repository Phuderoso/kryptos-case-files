#!/usr/bin/env bash
# Registered repro of cycle 263 (case 248, PREREG263): REDUCED subset (~30-60 s, python3 + numpy + gcc with OpenMP), no external
# support (the bank perms97.bin is not in the repo). Reruns with pn263.py / pn263.c (and pn260.py / pn260.c for the regression)
# unchanged: K4's direct loads in the 4,992 cells, their brute-force recount, the same-alphabet regression on the identity frame
# and part D in full (10,000 shuffles, 209911). Part A behind the bank, the plants and part E are NOT rerun (~4.5 min with the
# bank; run run263.sh).
set -euo pipefail
R="$(git rev-parse --show-toplevel)"
W="$(mktemp -d)"
python3 "$R/ci/check_c263.py" "$R" > "$W/ci263.txt"
python3 "$R/ci/cmp_float.py" "$W/ci263.txt" "$R/data/cycle263/ci263_ref.txt"
echo "c263 OK (REDUCED): direct loads, recount 4992/4992, regression and part D match. Part A (bank), plants and E not rerun."
