# 00_START_HERE.md — ЧИТАТЬ ПЕРВЫМ

## ITFest 2026 CTF (4 декабря)
1. **`ITFEST_START.md`** — правила, тактика, первые шаги по категориям, карта репо.
2. **`docs/ITFEST_TRAIN_PLAN.md`** — что делать до соревнований.
3. Установка: `bash scripts/setup.sh` → проверка: `bash scripts/doctor.sh` и `bash scripts/selftest.sh`.

## На контесте открывай только это:
1. **`MAIN_CHEATSHEET.md`** — все команды по 6 категориям + Misc, кодировки, частые ошибки.
2. **`scripts/auto_triage.sh F`** — первым на любой новый файл: тип, категория, команды.
3. **`scripts/flag_hunt.py F_или_папка`** — найти флаг в файле, base64/hex/rot13, внутри zip.
4. **`scripts/decode_all.py 'строка'`** — многослойное декодирование (офлайн-CyberChef).

Скрипты работают из любой папки. Формат флага задаётся `export FLAG_RE='f13\{'`.

## Всё остальное — для подготовки заранее
`docs/`, `07_CHEATSHEETS/`, `COURSE/`, `06_MINI_CTF/` — справочники и тренировочные задачи. Во время контеста ищи по ним через `grep -ri 'слово' ~/ico2027/docs`.

## ICO (олимпиада) — отдельно
Чек-лист конца дня ICO (записи OBS, DIGEST.txt) — в конце `MAIN_CHEATSHEET.md`.
