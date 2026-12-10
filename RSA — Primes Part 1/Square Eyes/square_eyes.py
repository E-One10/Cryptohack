import gmpy2
import re
from Cryptodome.Util.number import inverse, long_to_bytes

with open('output.txt', 'r') as f:
    n, e, ct = map(int, re.findall(r'\d+', f.read()))
print('Here is the flag:', long_to_bytes(pow(ct, inverse(e, n - gmpy2.isqrt(n)), n)).decode())
