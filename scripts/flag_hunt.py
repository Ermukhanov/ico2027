#!/usr/bin/env python3
"""flag_hunt.py — ищет флаг везде: в файле, в папке рекурсивно, внутри zip,
а также в base64/hex/rot13/перевёрнутом виде.

Использование:
  python3 flag_hunt.py ФАЙЛ_ИЛИ_ПАПКА [--flag 'f13\\{']
"""
import argparse, base64, binascii, codecs, io, os, re, zipfile

DEFAULT = r"(f13|flag|ctf|ico)\{[^}\s]{1,200}\}"


def variants(data: bytes):
    yield "raw", data
    yield "utf16", data.replace(b"\x00", b"")
    txt = data.decode("latin-1")
    yield "rot13", codecs.encode(txt, "rot13").encode("latin-1")
    yield "reverse", data[::-1]
    for chunk in set(re.findall(rb"[A-Za-z0-9+/]{12,}={0,2}", data)):
        try:
            yield "base64", base64.b64decode(chunk + b"=" * (-len(chunk) % 4))
        except Exception:
            pass
    for chunk in set(re.findall(rb"(?:[0-9a-fA-F]{2}){6,}", data)):
        try:
            yield "hex", binascii.unhexlify(chunk)
        except Exception:
            pass


def scan_bytes(name, data, rx, hits, depth=0):
    for how, v in variants(data):
        for m in rx.finditer(v.decode("latin-1")):
            hits.add((name, how, m.group(0)))
    if depth < 3 and data[:2] == b"PK":
        try:
            with zipfile.ZipFile(io.BytesIO(data)) as z:
                for info in z.infolist():
                    if info.comment:
                        scan_bytes(f"{name}!{info.filename}#comment", info.comment, rx, hits, depth + 1)
                    try:
                        scan_bytes(f"{name}!{info.filename}", z.read(info), rx, hits, depth + 1)
                    except RuntimeError:
                        print(f"[!] {name}!{info.filename}: запаролен -> zip2john + john")
                if z.comment:
                    scan_bytes(f"{name}#zipcomment", z.comment, rx, hits, depth + 1)
        except zipfile.BadZipFile:
            pass


def main():
    p = argparse.ArgumentParser()
    p.add_argument("path")
    p.add_argument("--flag", default=DEFAULT)
    p.add_argument("--max-mb", type=int, default=200)
    a = p.parse_args()
    rx = re.compile(a.flag, re.I)
    hits = set()
    paths = []
    if os.path.isdir(a.path):
        for root, _, files in os.walk(a.path):
            paths += [os.path.join(root, f) for f in files]
    else:
        paths = [a.path]
    for f in paths:
        try:
            if os.path.getsize(f) > a.max_mb * 1024 * 1024:
                print(f"[skip] {f} больше {a.max_mb} МБ")
                continue
            scan_bytes(f, open(f, "rb").read(), rx, hits)
        except (OSError, PermissionError):
            pass
    if not hits:
        print("Флаг не найден. Дальше: binwalk -e, zsteg, exiftool, decode_all.py на подозрительные строки.")
    best = {}
    order = ["raw", "utf16", "base64", "hex", "rot13", "reverse"]
    for name, how, flag in hits:
        k = (name, flag)
        if k not in best or order.index(how) < order.index(best[k]):
            best[k] = how
    for (name, flag), how in sorted(best.items()):
        print(f"[{how:7}] {name}: {flag}")


if __name__ == "__main__":
    main()
