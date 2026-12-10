import sympy
from Cryptodome.Util.number import inverse

remainders = [588, 665, 216, 113, 642, 4, 836, 114, 851, 492, 819, 237]
primes = sympy.primerange(max(remainders) + 1, 1000)
for p in primes:
    x = remainders[1] * inverse(remainders[0], p) % p
    if remainders[1] * x % p == remainders[2]:
        print('Here is the flag: crypto{', p, ',', x, '}', sep='')
        break
