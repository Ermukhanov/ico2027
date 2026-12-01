import os
from Crypto.Util.number import getPrime, bytes_to_long
here = os.path.dirname(os.path.abspath(__file__))
e = 3
while True:
    p, q = getPrime(1024), getPrime(1024)
    if (p - 1) % e and (q - 1) % e:
        break
n = p * q
m = bytes_to_long(b"f13{cube_root_is_all_you_need}")
c = pow(m, e, n)
open(os.path.join(here, "..", "challenge", "output.txt"), "w").write(f"n = {n}\ne = {e}\nc = {c}\n")
