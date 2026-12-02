# Какие задачи чаще всего и чем решать

Основано на архиве FR13NDS (AITU CTF 2026: web×2, osint×3, rev, crypto, pwn) и общей статистике школьных/студенческих CTF. На ITFest 6 категорий. Ниже — что встречается чаще всего и каким скриптом бить.

> Главная команда на всё: `bash scripts/auto.sh <файл|папка|url|строка>` — сам прогоняет расшифровку, метаданные, стего, pcap и собирает кандидаты `f13{...}`.

## WEB (у FR13NDS этого больше всего — качай в первую очередь)
Частые темы, по убыванию:
1. **Broken access control / IDOR** — поменять id/роль, зайти куда нельзя (как Nightbyte). → `08_PAYLOADS/05_JWT_AUTH.md`
2. **Чтение исходника и логическая дыра** — дали код, баг в нём (как FastandFoodious). Читай код в первую очередь.
3. **JWT / cookie** — подделать токен, `alg:none`, слабый секрет. → `05_JWT_AUTH.md`
4. **SQL / NoSQL инъекции** → `01_SQLI.md`, `02_NOSQL_JSON.md`
5. **SSTI / LFI / command injection** → `04_LFI_PATH_CMD.md`
Старт по любой: `bash scripts/auto.sh URL` → потом нужный файл payload.

## CRYPTO
1. **RSA** со слабостью (маленький e, общий множитель, факторизуемый n) → `scripts/rsa_auto.py` + RsaCtfTool
2. **XOR** повторяющимся ключом (known-plaintext `f13{`) → `08_PAYLOADS/06_CRYPTO_SNIPPETS.md`
3. **Кодировки/классика** (base, Цезарь, Виженер) → `scripts/decode_all.py` + CyberChef, dcode.fr
4. **AES** (ECB, повтор nonce) → `06_CRYPTO_SNIPPETS.md`
Часто обёрнуто в ребус (как ноты в их crypto) — если обёртка жрёт время, уходи на другую.

## FORENSICS
1. **PCAP** — вытащить файлы/логины из трафика → `auto.sh F` (сам зовёт tshark export-objects)
2. **Стего в картинке** → `zsteg`, `steghide`, aperisolve.com
3. **Метаданные / вложенные файлы** → `exiftool`, `binwalk -e` (всё в `auto.sh`)
4. **Документы/архивы** (docx=zip, комментарий zip, пароль архива) → `08_PAYLOADS/08_FORENSICS_STEGO.md`

## MISC
1. **Многослойные кодировки** → `scripts/decode_all.py`, CyberChef Magic
2. **Архив-матрёшка** → `scripts/machine.sh`
3. **Эзотерические языки** (brainfuck, whitespace), QR, Python-джейл → `08_PAYLOADS/` + dcode.fr
Название задачи — почти всегда подсказка.

## REVERSE (сложнее — не первым делом)
1. ELF/EXE: Ghidra → `main` → сравнение с вводом; `ltrace` показывает strcmp
2. `.pyc`/PyInstaller, `.jar`, .NET, обфусцированный JS — свои декомпиляторы
→ `08_PAYLOADS/` (reverse-часть), dogbolt.org

## PWN (самое сложное — напоследок)
1. **ret2win** (переполнение буфера → прыжок на win) → `scripts/rop_template.py`
2. **ret2libc**, **format string** → `08_PAYLOADS/07_PWN_SNIPPETS.md`
Нужны: `checksec`, Ghidra, pwntools.

## OSINT (у них была! может быть и тут)
- Геолокация по фото: вывески, язык, марки машин, рельеф.
- Инструменты: `exiftool` (вдруг GPS в EXIF), Google Lens, Yandex Images, Google Street View.

## Правило дня
Берёшь любой артефакт → `bash scripts/auto.sh <он>` → смотришь «КАНДИДАТЫ ВО ФЛАГ». Пусто → идёшь в `08_PAYLOADS/` по категории. Застрял 30 минут → другая задача.
