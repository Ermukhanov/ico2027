import base64, codecs, io, os, zipfile, zlib
here = os.path.dirname(os.path.abspath(__file__))
data = open(os.path.join(here, "..", "challenge", "doll.zip"), "rb").read()
while data[:2] == b"PK":                       # распаковываем матрёшку
    z = zipfile.ZipFile(io.BytesIO(data)); data = z.read(z.namelist()[0])
s = bytes.fromhex(base64.b64decode(data).decode())   # base64 -> hex
s = zlib.decompress(base64.b32decode(s)).decode()     # base32 -> zlib
print(codecs.decode(s, "rot13"))                       # rot13
