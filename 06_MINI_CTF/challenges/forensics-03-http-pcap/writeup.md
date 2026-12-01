# Разбор: Leaky Intranet
1. Statistics → Protocol Hierarchy: только HTTP. `http.request` → 4 GET: index, favicon, `/backup/q3.zip`, `/flag.txt`.
2. `/flag.txt` = `f13{nope_not_this_one}` — приманка (на соревнованиях приманки бывают, проверяй смысл флага).
3. Export Objects → HTTP → сохранить `q3.zip`. `unzip -l` пусто интересного, но `unzip -z q3.zip` / `zipinfo` показывает **комментарий архива** с флагом.
4. Быстро: `python3 scripts/flag_hunt.py out/` находит флаг в комментарии zip.

**Урок:** из PCAP сначала выгрузи все файлы, потом ищи по ним.
