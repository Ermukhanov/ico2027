#!/usr/bin/env bash
# Estimate entropy.
# Usage: read the corresponding command in the field manual.
set -u
python3 "$(dirname "$0")/../entropy.py" "$1"
