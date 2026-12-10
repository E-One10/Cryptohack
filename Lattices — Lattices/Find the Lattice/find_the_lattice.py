import numpy as np
import re
from Cryptodome.Util.number import inverse, long_to_bytes


def gaussian_reduction(v1, v2):
    while True:
        if v2.dot(v2) < v1.dot(v1):
            v1, v2 = v2, v1
        m = round(v1.dot(v2) / v1.dot(v1))
        if not m:
            return v1, v2
        v2 = v2 - m * v1


with open('output.txt', 'r') as f:
    q, h, e = map(int, re.findall(r'\d+', f.read()))
f, g = gaussian_reduction(np.array([1, h]), np.array([0, q]))[0]
print('Here is the flag:', long_to_bytes(f * e % q * inverse(f, g) % g).decode())
