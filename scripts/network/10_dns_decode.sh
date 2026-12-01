#!/usr/bin/env bash
# Join DNS labels and try decoders.
# Usage: read the corresponding command in the field manual.
set -u
python3 "$(dirname "$0")/../dns_join_decode.py" "$1"
