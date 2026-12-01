#!/usr/bin/env bash
# Print length-extension notes.
# Usage: read the corresponding command in the field manual.
set -u
python3 "$(dirname "$0")/../length_extension_template.py"
