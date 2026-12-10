import re
from Cryptodome.Util.number import long_to_bytes
from sympy.ntheory import discrete_log

ciphertext = map(int, re.findall(r'\d+', open('output.txt', 'r').read()))
a, p, plaintext = 288260533169915, 1007621497415251, ''
for c in ciphertext:
    try:
        _ = discrete_log(p, c, a)
        plaintext += '1'
    except ValueError:
        plaintext += '0'
print('Here is the flag:', long_to_bytes(int(plaintext, 2)).decode())
