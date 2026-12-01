#!/usr/bin/env bash
# doctor.sh — что установлено, а чего нет. Запусти вечером 3 декабря и утром 4-го.
R="$(cd "$(dirname "$0")/.." && pwd)"
PY="$R/.venv/bin/python"; [ -x "$PY" ] || PY=python3
ok=0; bad=0
chk(){ local cat="$1"; shift; local line="  $cat:"; for t in "$@"; do
  if command -v "$t" >/dev/null 2>&1; then line+=" \033[32m$t\033[0m"; ok=$((ok+1)); else line+=" \033[31m[$t]\033[0m"; bad=$((bad+1)); fi; done; printf "$line\n"; }

echo "Инструменты (красный в [скобках] = нет):"
chk "База     " file strings xxd readelf objdump curl git jq unzip 7z sqlite3 nc
chk "Reverse  " gdb r2 ltrace strace upx ghidra
chk "PWN      " gdb checksec ROPgadget patchelf
chk "Forensics" binwalk foremost exiftool tshark tcpdump pngcheck mmls fls ffmpeg sox
chk "Stego    " zsteg steghide convert
chk "Crypto   " john hashcat openssl
chk "Web      " sqlmap ffuf gobuster nmap
chk "Misc     " zbarimg qrencode

echo
echo "Python-модули ($PY):"
"$PY" - <<'EOF'
mods = ["pwn", "Crypto", "gmpy2", "sympy", "z3", "requests", "bs4", "jwt", "PIL", "numpy",
        "scapy", "elftools", "pefile", "capstone", "flask"]
import importlib
good, miss = [], []
for m in mods:
    try:
        importlib.import_module(m); good.append(m)
    except Exception:
        miss.append(m)
print("  ok:  ", " ".join(good))
print("  НЕТ: ", " ".join(miss) if miss else "-")
EOF

echo
echo "Файлы репо:"
for f in wordlists/common.txt wordlists/rockyou.txt 05_REPOS/PayloadsAllTheThings 05_REPOS/ico-tasks 05_REPOS/RsaCtfTool; do
  [ -e "$R/$f" ] && printf "  \033[32mok\033[0m  %s\n" "$f" || printf "  \033[31mНЕТ\033[0m %s\n" "$f"
done
ls "$R"/tools/CyberChef/*.html >/dev/null 2>&1 && echo -e "  \033[32mok\033[0m  CyberChef офлайн" || echo -e "  \033[31mНЕТ\033[0m CyberChef офлайн (онлайн: https://gchq.github.io/CyberChef/)"

echo
echo "Итого: $ok есть, $bad нет. Без чего нельзя: gdb, python-модуль pwn, Crypto, tshark/Wireshark, binwalk, exiftool, curl."
