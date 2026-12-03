#!/usr/bin/env bash
# Check oferecido a quem audita este repo (por exemplo, a Voynich): valida VERDICTS.csv (schema v1) aqui dentro.
set -euo pipefail
python3 tools/verdicts_check.py VERDICTS.csv
