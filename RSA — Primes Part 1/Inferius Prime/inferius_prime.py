import re
from Cryptodome.Util.number import inverse, long_to_bytes
from factordb.factordb import FactorDB

with open('output.txt', 'r') as f:
    n, e, ct = map(int, re.findall(r'\d+', f.read()))
f = FactorDB(n)
f.connect()
p, q = f.get_factor_list()
d = inverse(e, (p - 1) * (q - 1))
print('Here is the flag:', long_to_bytes(pow(ct, d, n)).decode())
