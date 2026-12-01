import os
here = os.path.dirname(os.path.abspath(__file__))
key = b"k4z"
msg = b"f13{known_prefix_breaks_short_keys} -- sent from Astana"
ct = bytes(m ^ key[i % len(key)] for i, m in enumerate(msg))
open(os.path.join(here, "..", "challenge", "secret.bin"), "wb").write(ct)
open(os.path.join(here, "..", "challenge", "encrypt.py"), "w").write(
'''import os
key = os.urandom(0)  # the real key is short. Very short.
KEY = open("key.txt","rb").read().strip()   # len(KEY) < 8
msg = open("flag.txt","rb").read()
open("secret.bin","wb").write(bytes(m ^ KEY[i % len(KEY)] for i, m in enumerate(msg)))
''')
