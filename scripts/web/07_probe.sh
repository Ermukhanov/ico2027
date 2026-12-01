#!/usr/bin/env bash
# Probe common CTF paths.
# Usage: read the corresponding command in the field manual.
set -u
python3 "$(dirname "$0")/../web_probe.py" "$1"
