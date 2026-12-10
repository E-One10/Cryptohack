import gmpy2
import re
from Cryptodome.Util.number import inverse, long_to_bytes

with open('output.txt', 'r') as f:
    n, e, c = map(int, re.findall(r'\d+', f.read()))
print('Here is the flag:', long_to_bytes(gmpy2.iroot(c * inverse(2 ** (e * 456), n) % n + n * 28, e)[0]).decode())
