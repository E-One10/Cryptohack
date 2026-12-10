import hashlib
import re
from Cryptodome.Util.number import bytes_to_long

with open('private.key', 'r') as f:
    N, d = map(int, re.findall(r'\d+', f.read()))
h = bytes_to_long(hashlib.sha256(b'crypto{Immut4ble_m3ssag1ng}').digest())
print('Here is the flag:', pow(h, d, N))
