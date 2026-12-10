from Cryptodome.Util.number import long_to_bytes
from hashlib import sha256

bits = ''
for line in open('output.txt').read().splitlines():
    a, b, c, d, root = map(bytes.fromhex, eval(line))
    bits += str(int(sha256(sha256(a + b).digest() + sha256(c + d).digest()).digest() == root))
print('Here is the flag:', long_to_bytes(int(bits, 2)).decode())
