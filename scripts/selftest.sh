#!/usr/bin/env bash
# selftest.sh — прогоняет решатели всех задач 06_MINI_CTF и показывает, что работает.
R="$(cd "$(dirname "$0")/.." && pwd)"
PY="$R/.venv/bin/python"; [ -x "$PY" ] || PY=python3
pass=0; fail=0
for d in "$R"/06_MINI_CTF/challenges/*/; do
  n=$(basename "$d")
  out=$(cd "$d" && timeout 60 "$PY" solve/solve.py 2>&1)
  if echo "$out" | grep -qiE '(f13|ico)\{'; then echo "  OK   $n"; pass=$((pass+1))
  else echo "  FAIL $n -> $(echo "$out" | tail -1)"; fail=$((fail+1)); fi
done
echo "Итого: $pass OK, $fail FAIL (FAIL из-за отсутствующего tshark/pwntools лечится scripts/setup.sh)"
