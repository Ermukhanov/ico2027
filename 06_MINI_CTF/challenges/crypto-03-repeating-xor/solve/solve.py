import os
here = os.path.dirname(os.path.abspath(__file__))
ct = open(os.path.join(here, "..", "challenge", "secret.bin"), "rb").read()
known = b"f13{"
partial = bytes(c ^ k for c, k in zip(ct, known))          # первые 4 байта ключа
print("key prefix:", partial)
for klen in range(1, 8):                                     # длина ключа < 8
    key = partial[:klen]
    if len(key) < klen:
        continue
    pt = bytes(c ^ key[i % klen] for i, c in enumerate(ct))
    if all(32 <= b < 127 for b in pt):
        print(f"klen={klen} key={key!r}: {pt.decode()}")
        break
