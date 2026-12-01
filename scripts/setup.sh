#!/usr/bin/env bash
# setup.sh — ставит всё для 6 категорий ITFest (Web, Reverse, PWN, Crypto, Forensics, Misc).
# Kali / Ubuntu / Debian / WSL. Нужен интернет. Запуск из любой папки:
#   bash scripts/setup.sh            # всё
#   bash scripts/setup.sh --no-big   # без SecLists (~1 ГБ) и Ghidra
# Повторный запуск безопасен: уже установленное пропускается.
set -uo pipefail
R="$(cd "$(dirname "$0")/.." && pwd)"
BIG=1; [ "${1:-}" = "--no-big" ] && BIG=0
FAILED=()
say(){ printf '\n\033[1;36m==> %s\033[0m\n' "$*"; }

say "Репо: $R"
# Скрипты и шпаргалка ссылаются на ~/ico2027 — делаем ссылку, если репо лежит в другом месте
if [ "$R" != "$HOME/ico2027" ] && [ ! -e "$HOME/ico2027" ]; then
  ln -s "$R" "$HOME/ico2027" && echo "Создана ссылка ~/ico2027 -> $R"
fi

say "APT-пакеты (по одному, чтобы один отсутствующий не ломал всё)"
sudo apt-get update -y
PKGS=(
  # база
  git curl wget file binutils build-essential gcc-multilib python3-full python3-venv python3-pip python3-dev
  xxd bsdextrautils unzip zip p7zip-full unrar-free jq sqlite3 ruby ruby-dev netcat-openbsd socat
  # reverse / pwn
  gdb gdb-multiarch radare2 ltrace strace patchelf upx-ucl checksec
  # forensics / stego
  binwalk foremost libimage-exiftool-perl steghide pngcheck sleuthkit testdisk ffmpeg sox imagemagick
  tshark wireshark tcpdump qpdf poppler-utils
  # crypto / hashes
  john hashcat hashid openssl
  # web
  sqlmap ffuf gobuster nmap whatweb nikto
  # misc
  qrencode zbar-tools
)
for p in "${PKGS[@]}"; do
  dpkg -s "$p" >/dev/null 2>&1 && continue
  sudo DEBIAN_FRONTEND=noninteractive apt-get install -y "$p" >/dev/null 2>&1 \
    && echo "  + $p" || { echo "  ! $p не поставился"; FAILED+=("$p"); }
done
# Ghidra есть в репозиториях Kali; на Ubuntu ставь вручную с github.com/NationalSecurityAgency/ghidra/releases
[ $BIG = 1 ] && { dpkg -s ghidra >/dev/null 2>&1 || sudo apt-get install -y ghidra >/dev/null 2>&1 || FAILED+=("ghidra(ставь вручную)"); }

say "Python venv: $R/.venv"
[ -d "$R/.venv" ] || python3 -m venv "$R/.venv"
"$R/.venv/bin/python" -m pip install -q -U pip wheel setuptools
"$R/.venv/bin/python" -m pip install -q -r "$R/docs/requirements.txt" || FAILED+=("pip requirements")
"$R/.venv/bin/python" -m pip install -q gmpy2 ROPgadget flask pyjwt pyzbar name-that-hash flask-unsign stegcracker || true

say "zsteg (стего PNG/BMP)"
command -v zsteg >/dev/null || sudo gem install zsteg >/dev/null 2>&1 || FAILED+=("zsteg")

say "jwt_tool (атаки на JWT)"
[ -d "$R/05_REPOS/jwt_tool/.git" ] || git clone -q --depth 1 https://github.com/ticarpi/jwt_tool "$R/05_REPOS/jwt_tool" 2>/dev/null && echo "  + jwt_tool ($R/05_REPOS/jwt_tool/jwt_tool.py)" || FAILED+=("jwt_tool")

say "Внешние репозитории в 05_REPOS (их нет в git)"
mkdir -p "$R/05_REPOS"
clone(){ [ -d "$R/05_REPOS/$1/.git" ] && { echo "  = $1"; return; }; git clone -q --depth 1 "$2" "$R/05_REPOS/$1" && echo "  + $1" || FAILED+=("$1"); }
clone PayloadsAllTheThings https://github.com/swisskyrepo/PayloadsAllTheThings.git
clone ico-tasks            https://github.com/bysmaks/ico-tasks.git
clone volatility3          https://github.com/volatilityfoundation/volatility3.git
clone RsaCtfTool           https://github.com/RsaCtfTool/RsaCtfTool.git
[ $BIG = 1 ] && clone SecLists https://github.com/danielmiessler/SecLists.git
"$R/.venv/bin/python" -m pip install -q -e "$R/05_REPOS/volatility3" 2>/dev/null || true

say "Словари"
mkdir -p "$R/wordlists"
RY="$R/05_REPOS/SecLists/Passwords/Leaked-Databases/rockyou.txt.tar.gz"
if [ ! -f "$R/wordlists/rockyou.txt" ]; then
  if [ -f /usr/share/wordlists/rockyou.txt.gz ]; then gunzip -c /usr/share/wordlists/rockyou.txt.gz > "$R/wordlists/rockyou.txt"
  elif [ -f /usr/share/wordlists/rockyou.txt ]; then ln -s /usr/share/wordlists/rockyou.txt "$R/wordlists/rockyou.txt"
  elif [ -f "$RY" ]; then tar -xzf "$RY" -C "$R/wordlists"
  else FAILED+=("rockyou.txt"); fi
fi

say "CyberChef офлайн (откроется в браузере без интернета)"
if [ ! -f "$R/tools/CyberChef/index.html" ] && [ ! -n "$(ls "$R"/tools/CyberChef/CyberChef_*.html 2>/dev/null)" ]; then
  mkdir -p "$R/tools/CyberChef"
  URL=$(curl -s https://api.github.com/repos/gchq/CyberChef/releases/latest | grep -o 'https://[^"]*CyberChef_[^"]*\.zip' | head -1)
  if [ -n "$URL" ] && curl -sL "$URL" -o /tmp/cyberchef.zip; then
    unzip -qo /tmp/cyberchef.zip -d "$R/tools/CyberChef" && echo "  + CyberChef: $(ls "$R"/tools/CyberChef/*.html | head -1)"
  else FAILED+=("CyberChef"); fi
fi

say "pwndbg для gdb (удобный вывод регистров/стека)"
if [ ! -d "$HOME/pwndbg" ]; then
  git clone -q --depth 1 https://github.com/pwndbg/pwndbg "$HOME/pwndbg" && (cd "$HOME/pwndbg" && ./setup.sh >/dev/null 2>&1) || FAILED+=("pwndbg")
fi

chmod +x "$R"/scripts/*.sh "$R"/scripts/*/*.sh "$R"/scripts/*.py 2>/dev/null

say "Готово. Проверка:"
bash "$R/scripts/doctor.sh"
if [ ${#FAILED[@]} -gt 0 ]; then
  printf '\n\033[1;33mНе поставилось: %s\033[0m\n' "${FAILED[*]}"
  echo "Это не критично: у каждой категории есть запасной вариант (см. ITFEST_START.md)."
fi
echo
echo "Дальше каждый раз в новом терминале:  source $R/.venv/bin/activate"
