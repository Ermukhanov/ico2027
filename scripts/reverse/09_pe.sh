#!/usr/bin/env bash
# PE overview.
# Usage: read the corresponding command in the field manual.
set -u
python3 "$(dirname "$0")/../pe_triage.py" "$1"
