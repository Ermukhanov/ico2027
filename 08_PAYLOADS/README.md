# 08_PAYLOADS — арсенал готовых строк (копируй и вставляй)

Открывай нужный файл под тип задачи. Все payload — только по разрешённой задаче ITFest. Флаг: `f13{...}`.

| Файл | Когда |
|---|---|
| `00_ONLINE_TOOLS.md` | **Сайты по категориям** — какие вкладки открыть |
| `01_SQLI.md` | поле ввода, `?id=`, логин → SQL инъекция |
| `02_NOSQL_JSON.md` | JSON-API, MongoDB, GraphQL, трюки с JSON |
| `03_XSS.md` | ввод отражается, есть «бот-админ» |
| `04_LFI_PATH_CMD.md` | `?file=`, ping/конвертер, `?url=`, XML, `{{7*7}}` (LFI/RCE/SSRF/XXE/SSTI) |
| `05_JWT_AUTH.md` | токен `eyJ...`, cookie, `/admin`, IDOR |
| `06_CRYPTO_SNIPPETS.md` | RSA/XOR/AES/хеши/z3 — куски кода для python3 |
| `07_PWN_SNIPPETS.md` | бинарник + `nc host port` — шаблоны pwntools |
| `08_FORENSICS_STEGO.md` | файл/картинка/звук/pcap/память/архив |

## Автоматические помощники (`scripts/`)
```bash
python3 ~/ico2027/scripts/web_recon.py http://TARGET/?id=1 --sqli --xss   # разведка Web за 1 команду
python3 ~/ico2027/scripts/flag_hunt.py ФАЙЛ_ИЛИ_ПАПКА                       # найти флаг везде
python3 ~/ico2027/scripts/decode_all.py 'строка'                            # многослойный декод
python3 ~/ico2027/scripts/rsa_auto.py output.txt                            # RSA — все типовые случаи
bash    ~/ico2027/scripts/auto_triage.sh ФАЙЛ                               # определить категорию файла
bash    ~/ico2027/scripts/machine.sh ФАЙЛ                                   # разобрать + зайти в архивы
```

## Как выбрать атаку (решающее дерево)
1. **Дали URL** → `web_recon.py` → смотри, что нашёл (cookie? параметры? пути?) → файл 01–05.
2. **Дали файл** → `auto_triage.sh` → `flag_hunt.py` → если бинарь: 07; если картинка/pcap/архив: 08.
3. **Дали числа/строку/шифр** → 06 + `decode_all.py` + CyberChef Magic.
4. **nc host port** → подключись, посмотри, что просит → pwn (07) или misc-джейл.
5. **Непонятно** → читай название задачи, оно почти всегда подсказка.
