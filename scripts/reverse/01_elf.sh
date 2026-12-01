#!/usr/bin/env bash
# ELF overview.
# Usage: read the corresponding command in the field manual.
set -u
python3 "$(dirname "$0")/../elf_triage.py" "$1"
