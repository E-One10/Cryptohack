import re
from Cryptodome.Util.number import inverse, long_to_bytes
from factordb.factordb import FactorDB

with open('output.txt', 'r') as f:
    n, e, ct = map(int, re.findall(r'\d+', f.read()))
f = FactorDB(n)
f.connect()
p, phi = set(f.get_factor_list()), n
for i in p:
    phi = phi * (i - 1) // i
print('Here is the flag:', long_to_bytes(pow(ct, inverse(e, phi), n)).decode())
