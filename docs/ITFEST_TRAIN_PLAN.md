# План подготовки к ITFest CTF (1–4 декабря 2026)

Соревнование **4 декабря 10:00–18:00**. Организаторы FR13NDS — сильная команда, лёгких «школьных» задач будет мало, но первые задачи в каждой категории обычно решаемы. Цель — **закрыть по 1–2 простых задачи в каждой из 6 категорий**: за счёт динамических очков это даёт больше, чем одна сложная.

Правило тренировки: **сначала сам 20–30 минут, потом подсказка, потом writeup**. Решатели `solve/solve.py` — только для проверки.

## Шаг 0 — установка (1 раз, нужен интернет, ~30–60 минут)
```bash
git clone https://github.com/Ermukhanov/ico2027 ~/ico2027   # или git pull, если уже есть
cd ~/ico2027 && bash scripts/setup.sh        # в поезде с медленным интернетом: --no-big
source .venv/bin/activate
bash scripts/doctor.sh && bash scripts/selftest.sh
```
Если что-то красное в `doctor.sh` — поставь до 4 декабря, на площадке может не быть времени.

## Блок 1 — локальные задачи репо (2–3 часа, интернет не нужен)
Порядок: `06_MINI_CTF/README.md`, сначала ★ задачи.
1. misc-01-matryoshka → научись `machine.sh` и `decode_all.py`
2. crypto-03-repeating-xor → known-plaintext по `f13{`
3. crypto-04-rsa-small-e → `rsa_auto.py`
4. forensics-03-http-pcap → Wireshark *Export Objects*
5. web-03-cookie-role → DevTools, cookies
6. reverse-01, reverse-02 → Ghidra/чтение кода
7. pwn-01-ret2win → понять, как работает переполнение и `checksec`

## Блок 2 — онлайн-практика (в поезде, 4–6 часов)
| Категория | Где | Что решать |
|---|---|---|
| Все | **picoCTF → picoGym** (play.picoctf.org/practice) | фильтр Medium, по 2–3 задачи в каждой категории |
| Web | **PortSwigger Web Security Academy** (portswigger.net/web-security) | Apprentice-лабы: SQL injection, Access control, Path traversal, Authentication, JWT |
| Crypto | **CryptoHack** (cryptohack.org) | Introduction, General (XOR, Encoding), RSA Starter |
| PWN / Reverse | **pwn.college** (Fundamentals) | Program Interaction, Reverse Engineering, Memory Errors (первые уровни) |
| Стиль организаторов | **AITU CTF 2026 Quals** на CTFtime (ctftime.org/event/3204 → Tasks/Writeups) | прочитай 3–5 writeup'ов: какие темы, какой уровень |
| ICO | `05_REPOS/ico-tasks` (ставится `setup.sh`) | задачи ICO 2025 с файлами |

## Блок 3 — повторение (3 декабря вечером, 1 час)
- Прочитай `ITFEST_START.md` и `MAIN_CHEATSHEET.md` целиком один раз — чтобы знать, где что лежит.
- Таблица кодировок в шпаргалке — запомни «на глаз».
- Проверь: Ghidra открывается, Wireshark открывает pcap, Burp запускается, `python3 -c "import pwn"` работает.
- Зарегистрируйся на itfest.fr13nds.team, подтверди почту, команда в **Senior League**.

## Минимум, который надо уметь руками к 4 декабря
- [ ] `file / strings / exiftool / binwalk -e` на любом файле за 1 минуту
- [ ] Wireshark: Follow TCP Stream, Export Objects
- [ ] CyberChef: From Base64, From Hex, XOR, Magic
- [ ] DevTools: менять cookie, смотреть запросы, повторять запрос (или Burp Repeater)
- [ ] Ghidra: открыть бинарь, найти `main`, прочитать декомпиляцию
- [ ] `pwntools`: `process`/`remote`, `recvuntil`, `sendline` — общаться с сервисом по `nc`
- [ ] RSA: что такое n, e, d, c, `pow(c, d, n)`, `long_to_bytes`
- [ ] Записать writeup за 3 минуты по `writeups/TEMPLATE.md`
