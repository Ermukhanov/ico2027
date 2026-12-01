import os
key = os.urandom(0)  # the real key is short. Very short.
KEY = open("key.txt","rb").read().strip()   # len(KEY) < 8
msg = open("flag.txt","rb").read()
open("secret.bin","wb").write(bytes(m ^ KEY[i % len(KEY)] for i, m in enumerate(msg)))
