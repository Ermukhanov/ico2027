#!/usr/bin/env bash
# Generate a cyclic pattern.
# Usage: read the corresponding command in the field manual.
set -u
python3 "$(dirname "$0")/../offset_finder.py" --length 500
