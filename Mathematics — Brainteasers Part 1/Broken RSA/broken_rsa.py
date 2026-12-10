import re
from Cryptodome.Util.number import long_to_bytes
from sympy.ntheory.residue_ntheory import sqrt_mod

n, ct = map(int, re.findall(r'\d{3,}', open('broken_rsa.txt', 'r').read()))
for a in sqrt_mod(ct, n, True):
    for b in sqrt_mod(a, n, True):
        for c in sqrt_mod(b, n, True):
            for d in sqrt_mod(c, n, True):
                plaintext = long_to_bytes(d)
                if b'crypto{' in plaintext:
                    print('Here is the flag:', plaintext.decode().split()[-1])
                    exit(0)
