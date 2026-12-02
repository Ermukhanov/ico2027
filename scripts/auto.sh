#!/usr/bin/env bash
# auto.sh — ОДНА команда на всё. Кидаешь файл, папку, URL или строку — скрипт сам прогоняет
# расшифровку, чтение метаданных, поиск скрытого и собирает всё, что похоже на флаг f13{...}.
#
#   bash ~/ico2027/scripts/auto.sh имя_файла
#   bash ~/ico2027/scripts/auto.sh папка/
#   bash ~/ico2027/scripts/auto.sh http://site/page?id=1
#   bash ~/ico2027/scripts/auto.sh 'aGVsbG8='          # строка прямо в аргументе
#
# Всё найденное собирается в конце в блок "КАНДИДАТЫ ВО ФЛАГ".
set -uo pipefail
R="$(cd "$(dirname "$0")/.." && pwd)"
PY="$R/.venv/bin/python"; [ -x "$PY" ] || PY=python3
if [ -z "${FLAG_RE:-}" ]; then FLAG_RE='(f13|flag|ctf|ico)\{[^}]{1,200}\}'; fi
T="${1:-}"
HITS="$(mktemp)"
OUT="$(mktemp)"
c(){ printf '\n\033[1;36m==== %s ====\033[0m\n' "$*"; }
# запустить команду: показать её вывод И собрать из него флаги
run(){ "$@" >"$OUT" 2>/dev/null; cat "$OUT"; grep -aoiE "$FLAG_RE" "$OUT" >>"$HITS" 2>/dev/null || true; }
add(){ grep -aoiE "$FLAG_RE" >>"$HITS" 2>/dev/null || true; }

[ -z "$T" ] && { echo "Использование: bash scripts/auto.sh <файл|папка|url|строка>"; exit 1; }

if [[ "$T" =~ ^https?:// ]]; then
  c "Это URL — запускаю web_recon"
  run "$PY" "$R/scripts/web_recon.py" "$T" --sqli --xss
  echo; echo "Дальше вручную: 08_PAYLOADS/01_SQLI.md, 03_XSS.md, 05_JWT_AUTH.md"

elif [ ! -e "$T" ]; then
  c "Это не файл — пробую как закодированную строку (base64/hex/binary/morse/rot/zlib, слоями)"
  run "$PY" "$R/scripts/decode_all.py" "$T" --depth 6
  if printf '%s' "$T" | grep -qiE '^[0-9a-f[:space:]]+$'; then
    c "Похоже на hex — пробую однобайтовый XOR"
    TMPH="$(mktemp)"; printf '%s' "$T" >"$TMPH"; run "$PY" "$R/scripts/xor_singlebyte.py" "$TMPH"; rm -f "$TMPH"
  fi

elif [ -d "$T" ]; then
  c "Это папка — ищу флаг во всех файлах рекурсивно"
  run "$PY" "$R/scripts/flag_hunt.py" "$T"
  c "Метаданные и строки по каждому файлу"
  find "$T" -type f | while read -r f; do
    exiftool "$f" 2>/dev/null | grep -aiE 'comment|author|title|description|keywords|artist' | sed "s#^#[exif $(basename "$f")] #"
    strings -a -n 6 "$f" 2>/dev/null | grep -aoiE "$FLAG_RE"
  done | tee -a "$HITS"

else
  c "Файл: $(file -b "$T")"
  c "1) Прямой поиск флага (файл, base64, hex, rot13, внутри zip)"
  run "$PY" "$R/scripts/flag_hunt.py" "$T"

  c "2) Строки + метаданные"
  strings -a -n 5 "$T" 2>/dev/null | grep -aoiE "$FLAG_RE" | tee -a "$HITS"
  exiftool "$T" 2>/dev/null | grep -aiE 'comment|author|title|description|keywords|artist|software|gps' | head -20
  exiftool "$T" 2>/dev/null | grep -aoiE "$FLAG_RE" >>"$HITS" 2>/dev/null || true

  c "3) Вложенные файлы (binwalk)"
  binwalk "$T" 2>/dev/null | head -25
  TMPX="$(mktemp -d)"; binwalk -e --directory "$TMPX" "$T" >/dev/null 2>&1
  if [ -n "$(ls -A "$TMPX" 2>/dev/null)" ]; then
    echo "  извлечено — проверяю на флаг:"
    run "$PY" "$R/scripts/flag_hunt.py" "$TMPX"
  fi

  c "4) Разбор по категории (auto_triage)"
  bash "$R/scripts/auto_triage.sh" "$T" 2>/dev/null | sed -n '/->/,/^$/p' | head -20

  if grep -qiE '^\s*n\s*[=:]' "$T" 2>/dev/null && grep -qiE '^\s*e\s*[=:]' "$T" 2>/dev/null; then
    c "4a) Похоже на RSA (есть n и e) — запускаю rsa_auto"
    run "$PY" "$R/scripts/rsa_auto.py" "$T"
  fi
  if file -b "$T" | grep -qiE 'data|ASCII text|hex'; then
    c "4b) Похоже на шифртекст — пробую однобайтовый XOR и decode_all"
    run "$PY" "$R/scripts/xor_singlebyte.py" "$T"
    run "$PY" "$R/scripts/decode_all.py" -f "$T" --depth 5
  fi

  if file -b "$T" | grep -qiE 'image|bitmap|PNG|JPEG'; then
    c "5) Картинка — стего"
    if command -v zsteg >/dev/null; then zsteg -a "$T" 2>/dev/null | grep -aiE "$FLAG_RE|text:" | head -10 | tee -a "$HITS"; fi
    if command -v steghide >/dev/null; then steghide extract -sf "$T" -p "" -xf /tmp/sh_out 2>/dev/null && grep -aoiE "$FLAG_RE" /tmp/sh_out >>"$HITS" 2>/dev/null; fi
    echo "  Не нашлось — попробуй aperisolve.com и StegSolve вручную."
  fi

  if file -b "$T" | grep -qiE 'pcap|capture'; then
    c "5) PCAP"
    if command -v tshark >/dev/null; then
      tshark -r "$T" -q -z io,phs 2>/dev/null | head -20
      D="$(mktemp -d)"; tshark -r "$T" --export-objects http,"$D" 2>/dev/null; tshark -r "$T" --export-objects smb,"$D" 2>/dev/null
      [ -n "$(ls -A "$D" 2>/dev/null)" ] && run "$PY" "$R/scripts/flag_hunt.py" "$D"
      echo "DNS-запросы:"; tshark -r "$T" -Y dns -T fields -e dns.qry.name 2>/dev/null | sort -u | head
    else echo "  tshark не установлен (scripts/setup.sh)"; fi
  fi
fi

printf '\n\033[1;32m========== КАНДИДАТЫ ВО ФЛАГ ==========\033[0m\n'
if [ -s "$HITS" ]; then
  grep -aoiE "$FLAG_RE" "$HITS" | sort -u
  echo; echo "Проверь смысл внутри {} — бывают приманки. Сдавай на платформе."
else
  echo "Автоматом не нашёл. Дальше руками:"
  echo "  - строку/шифр -> python3 scripts/decode_all.py '...'  + CyberChef (Magic)"
  echo "  - файл        -> xxd (magic-байты); картинку -> aperisolve.com; архив -> scripts/machine.sh"
  echo "  - смотри 08_PAYLOADS/ по категории и НАЗВАНИЕ задачи (часто подсказка)"
fi
rm -f "$HITS" "$OUT"
