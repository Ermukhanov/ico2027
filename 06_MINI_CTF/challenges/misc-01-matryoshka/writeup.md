# Разбор: Matryoshka
1. `file doll.zip` → Zip. Внутри `doll_4.zip` → ... → `core.txt` (5 слоёв). `machine.sh` проходит их сам.
2. `core.txt` — алфавит base64. Декод → только `0-9a-f` → hex.
3. Hex → только `A-Z2-7=` → base32 → байты начинаются с `78 9c` = **zlib**.
4. После zlib: `s13{...}` — первые буквы сдвинуты: ROT13 → флаг.
5. `decode_all.py` находит цепочку `base64 -> hex -> base32 -> zlib -> rot13` автоматически.

**Урок:** смотри на алфавит строки и магические байты (`78 9c` zlib, `1f 8b` gzip, `PK` zip, `89 50 4E 47` png).
