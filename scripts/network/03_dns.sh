#!/usr/bin/env bash
# Extract DNS queries.
# Usage: read the corresponding command in the field manual.
set -u
python3 "$(dirname "$0")/../dns_extract.py" "$1"
