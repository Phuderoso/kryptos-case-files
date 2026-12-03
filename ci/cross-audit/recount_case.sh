#!/usr/bin/env bash
# Recontagem de um caso: CASE_ID=<n> ci/cross-audit/recount_case.sh  -> reexecuta a repro registrada do ciclo do caso.
# Se o ciclo nao tem repro registrada em ci/reduced.yaml, so compila e confere sha256 (o runner avisa).
set -euo pipefail
: "${CASE_ID:?defina CASE_ID=<numero do caso>}"
pip install --quiet pyyaml numpy
python3 ci/run_repro.py --case "$CASE_ID"
