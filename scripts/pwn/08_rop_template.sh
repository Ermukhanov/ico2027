#!/usr/bin/env bash
# Print a ROP starter.
# Usage: read the corresponding command in the field manual.
set -u
python3 "$(dirname "$0")/../rop_template.py"
