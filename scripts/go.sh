#!/usr/bin/env bash
# go.sh — помощник на контесте. Запусти и выбери, что тебе дали.
#   bash ~/ico2027/scripts/go.sh
# Он сам запустит нужный инструмент и скажет, какой файл с payload открыть.
R="$(cd "$(dirname "$0")/.." && pwd)"
PY="$R/.venv/bin/python"; [ -x "$PY" ] || PY=python3
export FLAG_RE='f13\{'
c(){ printf '\033[1;36m%s\033[0m\n' "$*"; }     # голубой
g(){ printf '\033[1;32m%s\033[0m\n' "$*"; }     # зелёный
y(){ printf '\033[1;33m%s\033[0m\n' "$*"; }     # жёлтый

clear 2>/dev/null
g "============================================"
g "   ITFest CTF — помощник. Флаг: f13{...}"
g "============================================"
echo "Репо: $R"
echo
echo "Хочешь всё сразу — закрой это и запусти: bash scripts/auto.sh <файл|папка|url|строка>"
echo
echo "Или по шагам — что тебе дали в задаче?"
echo "  1) ФАЙЛ (картинка, бинарник, pcap, архив, что угодно)"
echo "  2) ССЫЛКУ / сайт (http://...)"
echo "  3) СТРОКУ или шифр (base64, hex, числа, непонятные символы)"
echo "  4) nc HOST PORT (подключиться к сервису)"
echo "  5) RSA (есть n, e, c)"
echo "  6) Проверить, что всё установлено"
echo "  7) Открыть шпаргалку / список сайтов"
echo
read -rp "Номер (1-7): " ch
echo

case "$ch" in
  1)
    read -rp "Путь к файлу: " F
    [ -f "$F" ] || { y "Нет такого файла"; exit 1; }
    c "== 1. Что это за файл =="; file "$F"
    c "== 2. Ищу флаг прямо сейчас (в файле, base64, hex, zip) =="
    "$PY" "$R/scripts/flag_hunt.py" "$F"
    c "== 3. Определяю категорию и даю команды =="
    bash "$R/scripts/auto_triage.sh" "$F"
    echo; y "Дальше по категории открой:"
    echo "  Картинка/звук/pcap/архив -> 08_PAYLOADS/08_FORENSICS_STEGO.md"
    echo "  Бинарник (ELF/EXE)        -> 08_PAYLOADS/07_PWN_SNIPPETS.md (+ Ghidra)"
    echo "  Непонятные байты          -> bash scripts/machine.sh \"$F\"  (зайдёт в архивы)"
    ;;
  2)
    read -rp "URL (например http://site/page?id=1): " U
    c "== Разведка сайта =="
    "$PY" "$R/scripts/web_recon.py" "$U" --sqli --xss
    echo; y "Нашёл параметры/формы? Открой нужный файл:"
    echo "  вход/логин/?id=    -> 08_PAYLOADS/01_SQLI.md"
    echo "  JSON-API / Mongo   -> 08_PAYLOADS/02_NOSQL_JSON.md"
    echo "  ввод отражается    -> 08_PAYLOADS/03_XSS.md"
    echo "  ?file= / ?url= / XML/ {{7*7}} -> 08_PAYLOADS/04_LFI_PATH_CMD.md"
    echo "  cookie eyJ... / JWT / /admin  -> 08_PAYLOADS/05_JWT_AUTH.md"
    ;;
  3)
    read -rp "Вставь строку (или путь к файлу через -f): " S
    c "== Пробую все кодировки слоями =="
    if [ -f "$S" ]; then "$PY" "$R/scripts/decode_all.py" -f "$S" --depth 6
    else "$PY" "$R/scripts/decode_all.py" "$S" --depth 6; fi
    echo; y "Не раскодировалось? Это шифр с ключом:"
    echo "  открой CyberChef (кнопка Magic) или dcode.fr (Cipher Identifier)"
    echo "  криптокод -> 08_PAYLOADS/06_CRYPTO_SNIPPETS.md"
    ;;
  4)
    read -rp "host: " H; read -rp "port: " P
    c "== Подключаюсь (Ctrl+C чтобы выйти) =="
    y "Смотри, что просит сервис. Если это бинарник-pwn -> 08_PAYLOADS/07_PWN_SNIPPETS.md"
    y "Если игра/вопросы/джейл -> автоматизируй через pwntools (remote)."
    command -v nc >/dev/null && nc "$H" "$P" || "$PY" -c "from pwn import *; remote('$H',$P).interactive()"
    ;;
  5)
    read -rp "Путь к файлу с n,e,c (или Enter чтобы ввести вручную): " F
    if [ -f "$F" ]; then "$PY" "$R/scripts/rsa_auto.py" "$F"
    else
      read -rp "n = " N; read -rp "e = " E; read -rp "c = " CC
      T=$(mktemp); printf 'n = %s\ne = %s\nc = %s\n' "$N" "$E" "$CC" > "$T"
      "$PY" "$R/scripts/rsa_auto.py" "$T"; rm -f "$T"
    fi
    echo; y "Не вышло? Попробуй: RsaCtfTool (05_REPOS) и factordb.com. Приёмы -> 08_PAYLOADS/06_CRYPTO_SNIPPETS.md"
    ;;
  6) bash "$R/scripts/doctor.sh" ;;
  7)
    echo "Открой в редакторе/браузере:"
    echo "  $R/ITFEST_START.md            — правила и тактика"
    echo "  $R/MAIN_CHEATSHEET.md         — все команды"
    echo "  $R/08_PAYLOADS/README.md      — готовые строки взлома"
    echo "  $R/08_PAYLOADS/00_ONLINE_TOOLS.md — сайты по категориям"
    command -v less >/dev/null && { read -rp "Показать шпаргалку здесь? (y/n): " a; [ "$a" = y ] && less "$R/MAIN_CHEATSHEET.md"; }
    ;;
  *) y "Не понял. Запусти ещё раз: bash scripts/go.sh" ;;
esac
echo
g "Нашёл флаг f13{...}? Сдай на платформе и запиши разбор: cp writeups/TEMPLATE.md writeups/задача.md"
