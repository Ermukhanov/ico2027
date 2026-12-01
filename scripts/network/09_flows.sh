#!/usr/bin/env bash
# Summarize IP flows.
# Usage: read the corresponding command in the field manual.
set -u
python3 "$(dirname "$0")/../pcap_summary.py" "$1"
