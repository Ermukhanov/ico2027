#!/usr/bin/env bash
# Print a format-string starter.
# Usage: read the corresponding command in the field manual.
set -u
python3 "$(dirname "$0")/../format_string_template.py"
