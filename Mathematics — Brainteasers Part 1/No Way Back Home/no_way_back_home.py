import hashlib
import math
import re
from Cryptodome.Cipher import AES
from Cryptodome.Util.number import inverse, long_to_bytes
from Cryptodome.Util.Padding import unpad

with open('out.txt', 'r') as f:
    f = f.read()
    p, q, vka, vkakb, vkb = map(int, re.findall(r'\d+', f)[:5])
    c = bytes.fromhex(re.findall(r"c = '[\da-f]+'", f)[0][5:-1])
n = p * q
d = math.gcd(vkakb, n)
k_A = inverse(inverse(vkakb // d, n // d) * vkb // d % (n // d), n)
v = vka * inverse(k_A, n) % n
key = hashlib.sha256(long_to_bytes(v)).digest()
cipher = AES.new(key, AES.MODE_ECB)
print('Here is the flag:', unpad(cipher.decrypt(c), 16).decode())
