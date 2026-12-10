import gmpy2
import re


def tonelli_shanks(a, p):
    s = len(bin(p - 1)) - len(bin(p - 1).rstrip('0'))
    q, z = (p - 1) >> s, 2
    while gmpy2.legendre(z, p) > -1:
        z += 1
    c, r, t, m = pow(z, q, p), pow(a, (q + 1) // 2, p), pow(a, q, p), s
    while t % p != 1:
        i = 1
        while pow(t, 1 << i, p) != 1:
            i += 1
        b = pow(c, 1 << (m - i - 1), p)
        r, t, c, m = r * b % p, t * b * b % p, pow(b, 2, p), i
    return r, p - r


with open('output.txt', 'r') as f:
    _a, _p = map(int, re.findall(r'\d+', f.read()))
print('Here is the flag:', min(tonelli_shanks(_a, _p)))
