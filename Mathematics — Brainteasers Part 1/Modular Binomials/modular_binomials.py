import math
import re

N, e1, e2, c1, c2 = map(int, re.findall(r'\d{2,}', open('data.txt', 'r').read()))
q = math.gcd(pow(5, -e1 * e2, N) * pow(c2, e1, N) - pow(2, -e1 * e2, N) * pow(c1, e2, N), N)
print('Here is the flag: crypto{', N // q, ',', q, '}', sep='')
