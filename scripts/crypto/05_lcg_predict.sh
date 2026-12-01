#!/usr/bin/env bash
# Predict future LCG states.
# Usage: read the corresponding command in the field manual.
set -u
python3 "$(dirname "$0")/../lcg_predict.py" "$1" "$2" "$3" -n 20
