import gmpy2
import re

with open('output.txt', 'r') as f:
    p, *ints = list(map(int, re.findall(r'\d+', f.read())))
a = list(filter(lambda i: gmpy2.legendre(i, p) == 1, ints))[0]
x = pow(a, (p + 1) // 4, p)
print('Here is the flag:', max(x, p - x))
