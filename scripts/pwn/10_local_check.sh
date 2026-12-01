#!/usr/bin/env bash
# Run a harmless local check.
# Usage: read the corresponding command in the field manual.
set -u
python3 "$(dirname "$0")/../pwn_local_check.py" "$1"
