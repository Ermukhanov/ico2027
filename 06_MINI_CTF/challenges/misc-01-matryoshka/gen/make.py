"""Генератор: python3 gen/make.py (перезаписывает challenge/doll.zip)."""
import base64, io, zipfile, zlib, codecs, os
here = os.path.dirname(os.path.abspath(__file__))
flag = b"f13{every_doll_has_another_doll}"
layer = base64.b32encode(zlib.compress(codecs.encode(flag.decode(), "rot13").encode()))
layer = base64.b64encode(layer.hex().encode())
data = layer
for i in range(5, 0, -1):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(f"doll_{i}.zip" if i < 5 else "core.txt", data)
    data = buf.getvalue()
open(os.path.join(here, "..", "challenge", "doll.zip"), "wb").write(data)
