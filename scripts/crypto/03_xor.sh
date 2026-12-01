#!/usr/bin/env bash
# Rank single-byte XOR keys.
# Usage: read the corresponding command in the field manual.
set -u
python3 "$(dirname "$0")/../xor_singlebyte.py" "$1"
