#!/usr/bin/env bash
# Try common Base encodings.
# Usage: read the corresponding command in the field manual.
set -u
python3 "$(dirname "$0")/../base_decode.py" "$1"
