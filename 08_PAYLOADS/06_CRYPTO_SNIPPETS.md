# Crypto — готовые куски кода (вставляй в python3)

Всё работает в `.venv` (есть pwntools, pycryptodome, gmpy2, sympy, z3).

## База
```python
from Crypto.Util.number import long_to_bytes, bytes_to_long, inverse, getPrime, isPrime
import gmpy2, sympy
# текст <-> число
bytes_to_long(b"f13{...}")
long_to_bytes(123456789)
```

## XOR
```python
from pwn import xor
xor(ct, b"key")                       # повтор ключа автоматически
xor(ct, b"f13{")                       # known-plaintext: первые байты ключа
# однобайтовый перебор:
for k in range(256):
    p = bytes(c ^ k for c in ct)
    if b"f13" in p: print(k, p)
```

## RSA — все типовые случаи
```python
# 0) всегда сначала:  python3 ~/ico2027/scripts/rsa_auto.py output.txt
#    и:               RsaCtfTool --publickey key.pem --uncipherfile cipher  (05_REPOS/RsaCtfTool)

# 1) известны p,q
d = inverse(e, (p-1)*(q-1)); m = pow(c, d, n); print(long_to_bytes(m))

# 2) маленький e, короткое сообщение (m^e < n): кубический корень
m, exact = gmpy2.iroot(c, e); print(long_to_bytes(int(m)))

# 3) n факторизуется (маленький / есть на factordb.com)
p, q = list(sympy.factorint(n)); d = inverse(e,(p-1)*(q-1)); print(long_to_bytes(pow(c,d,n)))

# 4) два ключа с общим множителем
import math; p = math.gcd(n1, n2); q = n1//p
d = inverse(e,(p-1)*(q-1)); print(long_to_bytes(pow(c1,d,n1)))

# 5) p и q близки (Ферма)
a = gmpy2.isqrt(n)+1
while not gmpy2.is_square(a*a-n): a+=1
b = gmpy2.isqrt(a*a-n); p,q = a+b,a-b

# 6) одно сообщение, один e, несколько n (Хастад, e=3): CRT + корень
```

## AES
```python
from Crypto.Cipher import AES
AES.new(key, AES.MODE_ECB).decrypt(ct)
AES.new(key, AES.MODE_CBC, iv).decrypt(ct)
# ECB детект: одинаковые 16-байтовые блоки шифртекста при одинаковом открытом тексте
blocks = [ct[i:i+16] for i in range(0,len(ct),16)]
print("ECB!" if len(blocks)!=len(set(blocks)) else "не ECB")
```

## Хеши / пароли
```bash
hashid 'ХЕШ'                                         # что за хеш
hashcat -m 0   hash.txt ~/ico2027/wordlists/rockyou.txt   # MD5
hashcat -m 100 hash.txt ~/ico2027/wordlists/rockyou.txt   # SHA1
hashcat -m 1400 hash.txt ~/ico2027/wordlists/rockyou.txt  # SHA256
hashcat -m 1800 hash.txt ~/ico2027/wordlists/rockyou.txt  # sha512crypt $6$
hashcat -m 3200 hash.txt ~/ico2027/wordlists/rockyou.txt  # bcrypt $2y$
john hash.txt --wordlist=~/ico2027/wordlists/rockyou.txt
# онлайн (быстрее для известных): crackstation.net
```

## Классика (подстановки) — dcode.fr решает всё
- Цезарь/ROT: `decode_all.py` перебирает сдвиги.
- Виженер: dcode.fr → Vigenere (есть автоанализ ключа); quipqiup.com — подстановка по частотам.
- Base-что угодно: `decode_all.py`.
- Атбаш, Морзе, A1Z26, Bacon, Rail fence, Playfair — dcode.fr «Cipher Identifier».

## z3 — когда «подбери число/символы под условия»
```python
from z3 import *
s = Solver(); x = [BitVec(f'x{i}',8) for i in range(8)]
for xi in x: s.add(xi>=32, xi<127)
# s.add(условия из задачи ...)
print(s.check(), [s.model()[xi] for xi in x] if s.check()==sat else "")
```
