#!/usr/bin/env python3
"""xor_singlebyte.py — перебор однобайтового XOR-ключа.

Если дан hex-файл/hex-строка — сам переведёт из hex. Кандидаты с флагом
(f13/flag/ctf/ico) показываются первыми и помечаются [FLAG].

  python3 xor_singlebyte.py cipher.hex
  python3 xor_singlebyte.py --flag 'f13\\{' data.bin
"""
import argparse, re
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("file")
ap.add_argument("--flag", default=r"(f13|flag|ctf|ico)\{[^}]{1,120}\}")
a = ap.parse_args()
raw = Path(a.file).read_bytes().strip()
# если это hex — декодируем
try:
    txt = raw.decode().strip()
    if re.fullmatch(r"[0-9a-fA-F\s]+", txt) and len(txt.replace(" ", "")) % 2 == 0:
        raw = bytes.fromhex(re.sub(r"\s", "", txt))
except Exception:
    pass

rx = re.compile(a.flag.encode(), re.I)
rows = []
for k in range(256):
    o = bytes(x ^ k for x in raw)
    printable = sum(32 <= x < 127 or x in (9, 10, 13) for x in o) / max(1, len(o))
    m = rx.search(o)
    rows.append((1 if m else 0, printable, k, o))

rows.sort(key=lambda r: (r[0], r[1]), reverse=True)
found = False
for isflag, pr, k, o in rows[:12]:
    tag = "[FLAG] " if isflag else "       "
    if isflag:
        found = True
        print(f"{tag}0x{k:02x}: {rx.search(o).group(0).decode('latin-1')}   (весь текст: {o[:100]!r})")
    else:
        print(f"{tag}0x{k:02x} p={pr:.2f}: {o[:80]!r}")
if not found:
    print("\nФлаг не найден однобайтовым XOR. Попробуй: многобайтовый ключ (08_PAYLOADS/06_CRYPTO_SNIPPETS.md) или decode_all.py")
