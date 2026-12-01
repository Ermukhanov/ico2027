#!/usr/bin/env bash
# Search embedded signatures.
# Usage: read the corresponding command in the field manual.
set -u
python3 "$(dirname "$0")/../magic_scan.py" "$1"
