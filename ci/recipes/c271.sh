#!/usr/bin/env bash
# Cycle 271 (audit, no case file): HASHES*.txt census (I-551). Read-only; python3 + git. ~2 s.
set -euo pipefail
R="$(git rev-parse --show-toplevel)"
W="$(mktemp -d)"
python3 "$R/tools/cycle271/test_hashaudit271.py"
(cd "$R" && python3 tools/cycle271/hashaudit271.py) > "$W/hashaudit271.tsv"
diff "$W/hashaudit271.tsv" "$R/data/cycle271/hashaudit271.tsv"
echo "c271 OK: control 5/5 classes, census identical (0 MISMATCH)."
