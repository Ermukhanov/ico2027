#!/usr/bin/env bash
# Print common hashes.
# Usage: read the corresponding command in the field manual.
set -u
python3 "$(dirname "$0")/../hash_report.py" "$1"
