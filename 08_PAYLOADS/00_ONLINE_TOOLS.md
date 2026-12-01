# Сайты и инструменты по категориям (вкладки на контест)

Браузерный ИИ-чат разрешён только как справочник. Эти сайты — разрешены (обычные инструменты, не агенты).

## Открой сразу (нужны всем)
- **CyberChef** — https://gchq.github.io/CyberChef/ (или офлайн: `tools/CyberChef/*.html`). Кнопка **Magic** определяет кодировку.
- **dcode.fr** — любой шифр/кодировка, есть «Cipher Identifier».
- **CrackStation** — https://crackstation.net — хеш по словарю за секунду.
- Платформа задачи: https://itfest.fr13nds.team/ · Discord/Telegram IT FEST.

## Web
- **PayloadsAllTheThings** — github.com/swisskyrepo/PayloadsAllTheThings (локально в `05_REPOS/`)
- **HackTricks** — book.hacktricks.xyz (чеклисты по каждой уязвимости)
- **PortSwigger Web Security Academy** — portswigger.net/web-security (теория + лабы)
- Burp Suite Community — проксировать и повторять запросы (Repeater)
- **jwt.io** — разбор и подделка JWT
- revshells.com — генератор reverse shell команд
- Decoder: urlencoder.org, встроенный DevTools

## Crypto
- **dcode.fr** — классика, подстановки, Виженер
- **factordb.com** — факторизация n для RSA (вставь n)
- **quipqiup.com** — автовзлом подстановочных шифров
- **CyberChef** — XOR, base, многослойка
- RsaCtfTool (локально `05_REPOS/RsaCtfTool`), alpertron.com.ar/ECM.HTM (факторизация в браузере)
- SageMathCell — sagecell.sagemath.org (тяжёлая математика онлайн)

## Reverse
- **Ghidra** (локально) — декомпилятор, главный инструмент
- **dogbolt.org** — несколько декомпиляторов онлайн разом (Ghidra, Hex-Rays, angr)
- **godbolt.org** — compiler explorer (понять, что делает код)
- decompiler: jadx (apk), dnSpy (.NET), uncompyle6/pycdc (pyc), deobfuscate.io (JS)

## PWN
- **pwntools** (локально), HackTricks → Binary Exploitation
- libc database: **libc.rip** и libc.blukat.me (найти версию libc по утечке адреса)
- **GTFOBins** — gtfobins.github.io (эскалация, выход из ограниченной оболочки)

## Forensics / Stego
- **aperisolve.com** — грузишь картинку, прогоняет zsteg/steghide/exif/binwalk разом
- **StegOnline** — georgeom.net/StegOnline/ (битовые плоскости в браузере)
- StegSolve (java, локально), Audacity (аудио-спектрограмма)
- **hexed.it** — hex-редактор в браузере (чинить magic-байты)
- Wireshark (локально) — PCAP

## Misc / кодировки
- **CyberChef Magic**, dcode.fr Identifier
- brainfuck/ook/whitespace/jsfuck — исполнить на **tio.run** или dcode.fr
- QR/штрихкод: `zbarimg`, или онлайн — zxing.org/w/decode
- esoteric языки, морзе, семафор — dcode.fr

## OSINT (если будет)
- Google dorks, Wayback Machine (web.archive.org), exiftool для GPS
- поиск по картинке: Google Lens, Yandex Images; геолокация — GeoGuessr-навыки

## Reverse-shell / приём данных (для XSS/SSRF/эксфильтрации)
- **webhook.site** — моментальный URL, видно все входящие запросы (украденный cookie прилетит сюда)
- requestbin, ngrok (туннель на свой порт), interactsh
