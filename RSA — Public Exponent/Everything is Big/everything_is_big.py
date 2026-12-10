import re
from Cryptodome.Util.number import inverse, long_to_bytes
from factordb.factordb import FactorDB

with open('output.txt', 'r') as f:
    N, e, c = map(lambda x: int(x, 16), re.findall(r'0x[\da-f]+', f.read()))
f = FactorDB(N)
f.connect()
p, q = f.get_factor_list()
d = inverse(e, (p - 1) * (q - 1))
print('Here is the flag:', long_to_bytes(pow(c, d, N)).decode())
