import gmpy2
import itertools
import re
from Cryptodome.Util.number import long_to_bytes
from sympy.ntheory.modular import crt

with open('output.txt', 'r') as f:
    f = f.read()
    n = list(map(lambda x: int(x[4:]), re.findall(r'n = \d+', f)))
    c = list(map(lambda x: int(x[4:]), re.findall(r'c = \d+', f)))
comb = itertools.combinations(zip(n, c), 3)
for i in comb:
    n, c = [i[0][0], i[1][0], i[2][0]], [i[0][1], i[1][1], i[2][1]]
    m = gmpy2.iroot(crt(n, c)[0], 3)
    if m[1]:
        print('Here is the flag:', long_to_bytes(m[0]).decode().split()[-1])
        break
