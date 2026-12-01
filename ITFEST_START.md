# ITFest 2026 CyberSecurity CTF — НАЧНИ ОТСЮДА

> 🎯 **Не знаешь, что делать с задачей? Запусти `bash scripts/go.sh` — он подскажет.**

## Факты из положения
| | |
|---|---|
| Когда | **4 декабря 2026, 10:00–18:00** (GMT+5). Награждение 5 декабря, 16:30 |
| Где | https://itfest.fr13nds.team/ (rCTF), офлайн: Astana IT University, блок 1, 3 этаж, Open Space |
| Формат | Jeopardy, задания **на английском** |
| Категории | Web · Reverse · PWN · Crypto · Forensics · Misc |
| Флаг | **`f13{...}`** (если в задании не сказано иначе) |
| Лига | **Senior League** — все в команде студенты колледжа/вуза, до 5 человек. Призы 150/100/50 тыс. ₸ |
| Очки | Каждая задача 500, дешевеет с каждой решившей командой. При равенстве выше тот, кто раньше сдал последний флаг |
| Организаторы | FR13NDS TEAM (№1 в Казахстане на CTFtime) + AITU |

**Регистрация:** аккаунт на сайте → подтвердить почту → капитан создаёт команду и выбирает **Senior League** (потом не поменять!) → раздаёт токен команды. Регистрация и вход в команду **закрываются в 10:00**.

## Правила, за которые банят
- ❌ **Агентный ИИ запрещён**: Claude Code, Codex, pentestcode, Deepseek Harness и аналоги. Свой агент тоже. Бан навсегда с публичным объявлением.
- ✅ Браузерный ИИ-чат (ChatGPT/Claude в браузере) — **только как справочник** («что делает функция X», «что такое padding oracle»), не «реши задачу».
- ❌ Перебор флагов, боты для автосдачи. ❌ Атаки на платформу. ❌ Обмен флагами с другими командами.
- ✅ Любые инструменты и скрипты, если не ломают платформу — весь этот репо разрешён.
- 📝 Могут попросить **writeup** — после каждого флага пиши 3–5 строк в `writeups/` (шаблон там).

## Утро 4 декабря (до 10:00)
```bash
cd ~/ico2027 && git pull
source .venv/bin/activate
bash scripts/doctor.sh          # всё ли на месте
export FLAG_RE='f13\{'          # скрипты будут искать именно этот формат
mkdir -p ~/ctf/itfest && cd ~/ctf/itfest
```
Открыть вкладки: платформа · CyberChef (`tools/CyberChef/*.html` или онлайн) · dcode.fr · Discord/Telegram IT FEST · `MAIN_CHEATSHEET.md`.
Убедиться, что Claude Code / Codex / Джарвис **закрыты**.

## Тактика на 8 часов
1. **10:00–10:30 — разведка.** Открыть ВСЕ задачи, по каждой 1 минута: категория, что дали (файл/URL/nc), сколько решивших. Записать в общий список команды.
2. **Сначала то, что решают другие.** Динамические очки: задача с 10 решениями — лёгкая, бери. С 0 решений в первый час — не лезь.
3. **Раздели категории в команде** (если вас несколько): Web · Crypto+Misc · Reverse+PWN · Forensics.
4. **Правило 30 минут:** нет прогресса — записал, что пробовал, переключился. Вернёшься свежим.
5. **Флаг нашёл — сразу сдавай** (тай-брейк по времени последнего флага) и пиши writeup.
6. **17:30** — дожимай только то, что почти решено.

## Первые шаги по категориям (подробно — `MAIN_CHEATSHEET.md`)
| Категория | Первые 5 минут |
|---|---|
| **Любой файл** | `bash scripts/auto_triage.sh F` → `python3 scripts/flag_hunt.py F` |
| **Web** | Исходник страницы (Ctrl+U), DevTools → Network/Cookies/Storage, `robots.txt`, `.git/`, исходники если дали (`app.py`, `Dockerfile`) — **читай код, баг обычно там** |
| **Crypto** | Что дали: числа n,e,c → `scripts/rsa_auto.py`; странная строка → `scripts/decode_all.py`; исходник шифрования → ищи, где ошибка (повтор nonce/ключа, маленький e, ECB, XOR) |
| **Reverse** | `file`, `strings`, Ghidra → `main` → найди сравнение с вводом. Python/.pyc/JS — читай как текст |
| **PWN** | `checksec`, исходник (если есть), Ghidra → где ввод → `gets/read/scanf/printf(buf)` → ищи переполнение или format string |
| **Forensics** | `file`, `exiftool`, `binwalk -e`, pcap → Wireshark *Statistics → Protocol Hierarchy* и *File → Export Objects → HTTP* |
| **Misc** | Прочитай описание дважды — подсказка в названии. CyberChef Magic, `decode_all.py`, QR → `zbarimg`, архив в архиве → `machine.sh` |

## Карта репо
| Что | Где |
|---|---|
| **Готовые payload (SQL/XSS/JSON/JWT…)** | **`08_PAYLOADS/`** (начни с `08_PAYLOADS/README.md`) |
| Сайты по категориям | `08_PAYLOADS/00_ONLINE_TOOLS.md` |
| Разведка Web за 1 команду | `scripts/web_recon.py URL --sqli --xss` |
| Все команды по категориям | `MAIN_CHEATSHEET.md` |
| Авторазбор файла | `scripts/auto_triage.sh`, `scripts/machine.sh` (заходит в архивы) |
| Поиск флага везде | `scripts/flag_hunt.py ФАЙЛ_ИЛИ_ПАПКА` |
| Многослойный декодер | `scripts/decode_all.py 'строка'` |
| RSA | `scripts/rsa_auto.py`, `05_REPOS/RsaCtfTool` |
| Payload-справочник для Web | `05_REPOS/PayloadsAllTheThings` |
| Если застрял | `COURSE/WHEN_STUCK.md` |
| План подготовки до соревнований | `docs/ITFEST_TRAIN_PLAN.md` |
| Установка / проверка | `scripts/setup.sh`, `scripts/doctor.sh` |
