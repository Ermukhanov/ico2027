#!/usr/bin/env python3
"""decode_all.py — «магия» как в CyberChef, но офлайн.

Пробует многослойные декодирования (base64/32/58/85/16, hex, binary, octal,
decimal, url, rot1..25, atbash, reverse, morse, zlib/gzip) и печатает всё,
что похоже на текст или содержит флаг.

Использование:
  python3 decode_all.py 'СТРОКА'
  python3 decode_all.py -f file.txt
  python3 decode_all.py -f file.txt --depth 6 --flag 'f13\\{'
"""
import argparse, base64, binascii, codecs, gzip, re, string, sys, urllib.parse, zlib

DEFAULT_FLAG = r"(f13|flag|ctf|ico)\{[^}]{1,200}\}"
B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
MORSE = {".-":"A","-...":"B","-.-.":"C","-..":"D",".":"E","..-.":"F","--.":"G","....":"H","..":"I",".---":"J",
         "-.-":"K",".-..":"L","--":"M","-.":"N","---":"O",".--.":"P","--.-":"Q",".-.":"R","...":"S","-":"T",
         "..-":"U","...-":"V",".--":"W","-..-":"X","-.--":"Y","--..":"Z","-----":"0",".----":"1","..---":"2",
         "...--":"3","....-":"4",".....":"5","-....":"6","--...":"7","---..":"8","----.":"9",
         "..--.-":"_","-.--.":"{","-.--.-":"}",".-.-.-":".","--..--":",","..--..":"?","-.-.--":"!"}


def printable(b: bytes) -> float:
    if not b:
        return 0
    ok = sum(32 <= c < 127 or c in (9, 10, 13) for c in b)
    return ok / len(b)


def b58decode(s: str) -> bytes:
    n = 0
    for ch in s:
        n = n * 58 + B58.index(ch)
    out = n.to_bytes((n.bit_length() + 7) // 8, "big")
    pad = len(s) - len(s.lstrip("1"))
    return b"\x00" * pad + out


def rot(s: str, k: int) -> str:
    r = []
    for c in s:
        if c in string.ascii_lowercase:
            r.append(chr((ord(c) - 97 + k) % 26 + 97))
        elif c in string.ascii_uppercase:
            r.append(chr((ord(c) - 65 + k) % 26 + 65))
        else:
            r.append(c)
    return "".join(r)


def decoders(data: bytes):
    s = data.decode("latin-1").strip()
    compact = re.sub(r"\s+", "", s)
    if re.fullmatch(r"[A-Za-z0-9+/=_-]{4,}", compact):
        try:
            yield "base64", base64.b64decode(compact.replace("-", "+").replace("_", "/") + "=" * (-len(compact) % 4), validate=False)
        except Exception:
            pass
    if re.fullmatch(r"[A-Z2-7=]{8,}", compact):
        try:
            yield "base32", base64.b32decode(compact + "=" * (-len(compact) % 8))
        except Exception:
            pass
    if re.fullmatch(r"[1-9A-HJ-NP-Za-km-z]{6,}", compact):
        try:
            yield "base58", b58decode(compact)
        except Exception:
            pass
    try:
        yield "base85", base64.b85decode(compact)
    except Exception:
        pass
    try:
        yield "ascii85", base64.a85decode(compact, adobe=compact.startswith("<~"))
    except Exception:
        pass
    h = re.sub(r"(0x|\\x|[\s:,])", "", s)
    if re.fullmatch(r"[0-9a-fA-F]{4,}", h) and len(h) % 2 == 0:
        yield "hex", binascii.unhexlify(h)
    if re.fullmatch(r"[01\s]{8,}", s):
        bits = re.sub(r"\s", "", s)
        if len(bits) % 8 == 0:
            yield "binary", int(bits, 2).to_bytes(len(bits) // 8, "big")
    parts = re.split(r"[\s,]+", s)
    if len(parts) > 2 and all(re.fullmatch(r"[0-7]{2,3}", p) for p in parts):
        yield "octal", bytes(int(p, 8) % 256 for p in parts)
    if len(parts) > 2 and all(p.isdigit() and int(p) < 256 for p in parts):
        yield "decimal", bytes(int(p) for p in parts)
    if "%" in s:
        yield "url", urllib.parse.unquote_to_bytes(s)
    if re.fullmatch(r"[.\-/ |]+", s) and ("." in s or "-" in s):
        words = re.split(r"\s*[/|]\s*", s)
        yield "morse", " ".join("".join(MORSE.get(c, "?") for c in w.split()) for w in words).encode()
    for name, fn in (("zlib", zlib.decompress), ("gzip", gzip.decompress)):
        if data[:2] not in (b"x\x9c", b"x\x01", b"x\xda", b"\x1f\x8b"):
            break
        try:
            yield name, fn(data)
        except Exception:
            pass
    if any(c.isalpha() for c in s):
        for k in range(1, 26):
            yield f"rot{k}", rot(s, k).encode("latin-1")
        yield "atbash", s.translate(str.maketrans(
            string.ascii_lowercase + string.ascii_uppercase,
            string.ascii_lowercase[::-1] + string.ascii_uppercase[::-1])).encode("latin-1")
    yield "reverse", data[::-1]


def walk(data, chain, depth, flag_re, seen, results, show_all):
    if depth == 0:
        return
    for name, out in decoders(data):
        if not out or out == data or out in seen:
            continue
        seen.add(out)
        c = chain + [name]
        txt = out.decode("latin-1")
        m = flag_re.search(txt)
        if m:
            results.append((0, c, m.group(0)))
        elif printable(out) > 0.95 and len(out) >= 4 and not name.startswith("rot") and name not in ("reverse", "atbash"):
            results.append((1, c, txt[:200]))
        elif show_all and printable(out) > 0.95:
            results.append((2, c, txt[:200]))
        # дальше идём только по «осмысленным» результатам, чтобы не взорваться
        compressed = out[:2] in (b"x\x9c", b"x\x01", b"x\xda", b"\x1f\x8b")
        if (printable(out) > 0.85 or compressed) and not name.startswith("rot") and name not in ("reverse", "atbash"):
            walk(out, c, depth - 1, flag_re, seen, results, show_all)
        elif m:
            pass


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("text", nargs="?")
    p.add_argument("-f", "--file")
    p.add_argument("--depth", type=int, default=5)
    p.add_argument("--flag", default=DEFAULT_FLAG, help="регулярка флага")
    p.add_argument("-a", "--all", action="store_true", help="показать и rot/reverse варианты")
    a = p.parse_args()
    if a.file:
        data = open(a.file, "rb").read()
    elif a.text is not None:
        data = a.text.encode("latin-1", "replace")
    else:
        data = sys.stdin.buffer.read()
    flag_re = re.compile(a.flag, re.I)
    m = flag_re.search(data.decode("latin-1"))
    if m:
        print(f"[FLAG] уже в исходнике: {m.group(0)}")
    res = []
    walk(data, [], a.depth, flag_re, {data}, res, a.all)
    if not res:
        print("Ничего читаемого. Попробуй CyberChef (Magic), xor_singlebyte.py, или это шифр с ключом (Vigenere и т.п.).")
        return
    res.sort(key=lambda r: (r[0], len(r[1])))
    for kind, chain, txt in res[:40]:
        tag = "[FLAG]" if kind == 0 else "[text]"
        print(f"{tag} {' -> '.join(chain)}: {txt}")


if __name__ == "__main__":
    main()
