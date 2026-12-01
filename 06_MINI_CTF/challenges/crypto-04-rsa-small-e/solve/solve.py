import os, re, gmpy2
from Crypto.Util.number import long_to_bytes
here = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(here, "..", "challenge", "output.txt")).read()
n, e, c = (int(re.search(rf"{k} = (\d+)", t).group(1)) for k in "nec")
# m^3 < n, поэтому модуль "не сработал": c = m^3 как обычное число
m, exact = gmpy2.iroot(c, e)
print(exact, long_to_bytes(int(m)).decode())
