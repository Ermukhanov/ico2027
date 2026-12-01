# Локальный мини-CTF ICO prep

17 полностью офлайн-заданий по всем 6 категориям ITFest (Web, Reverse, PWN, Crypto, Forensics, Misc) + Stego и Networking. Новые задания (флаг `f13{}`, условие на английском, как на ITFest) отмечены ★. Проверить, что все решатели работают: `bash scripts/selftest.sh`. Все артефакты хранятся здесь; веб-стенд привязывается только к `127.0.0.1`. Pwn ELF предназначены для Linux x86-64, исходники приложены.

## Маршрут

1. Прочитай условие и посчитай хеш артефакта.
2. Запиши гипотезу и проверь её подходящей локальной командой.
3. Запусти `solve/solve.py` только после самостоятельной попытки.
4. Сверь шаги с `writeup.md`; останови локальный сервер после Web-задачи.

## Задания

### ★ Новые, уровень ITFest — решай первыми
- [★ Matryoshka](challenges/misc-01-matryoshka/README.md) — Misc: архивы + многослойная кодировка.
- [★ Short Memory](challenges/crypto-03-repeating-xor/README.md) — Crypto: XOR с коротким ключом и известным началом флага.
- [★ Tiny Exponent](challenges/crypto-04-rsa-small-e/README.md) — Crypto: RSA с e=3.
- [★ Leaky Intranet](challenges/forensics-03-http-pcap/README.md) — Forensics: выгрузка файлов из PCAP, приманка.
- [★ Who Am I](challenges/web-03-cookie-role/README.md) — Web: подделка cookie.

### Базовые

- [Кодирование Base64](challenges/crypto-01-base64/README.md) — `crypto-01-base64`.
- [Однобайтовый XOR](challenges/crypto-02-single-xor/README.md) — `crypto-02-single-xor`.
- [Временная линия веб-журнала](challenges/forensics-01-web-log/README.md) — `forensics-01-web-log`.
- [Комментарий ZIP как улика](challenges/forensics-02-archive-metadata/README.md) — `forensics-02-archive-metadata`.
- [Фрагменты в DNS-запросах](challenges/network-01-dns-pcap/README.md) — `network-01-dns-pcap`.
- [ret2win в локальном бинарнике](challenges/pwn-01-ret2win/README.md) — `pwn-01-ret2win`.
- [Усечение длины до uint8_t](challenges/pwn-02-integer-wrap/README.md) — `pwn-02-integer-wrap`.
- [Скрытая строка в checker](challenges/reverse-01-xor-checker/README.md) — `reverse-01-xor-checker`.
- [Обратное преобразование](challenges/reverse-02-inverse-transform/README.md) — `reverse-02-inverse-transform`.
- [Младший бит пикселя](challenges/stego-01-pgm-lsb/README.md) — `stego-01-pgm-lsb`.
- [Просмотр исходника страницы](challenges/web-01-source-review/README.md) — `web-01-source-review`.
- [Локальный просмотрщик документов](challenges/web-02-local-path/README.md) — `web-02-local-path`.

Все флаги учебные; внешние сервисы не затрагиваются.
