#!/usr/bin/env bash
# Print JSON paths.
# Usage: read the corresponding command in the field manual.
set -u
python3 "$(dirname "$0")/../json_paths.py" "$1"
