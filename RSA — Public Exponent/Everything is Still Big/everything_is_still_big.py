import owiener
import re
from Cryptodome.Util.number import long_to_bytes

with open('output.txt', 'r') as f:
    N, e, c = map(lambda x: int(x, 16), re.findall(r'0x[\da-f]+', f.read()))
d = owiener.attack(e, N)
print('Here is the flag:', long_to_bytes(pow(c, d, N)).decode())
