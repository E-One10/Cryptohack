import gmpy2
import math


def chinese_remainder_theorem(a, p):
    n = math.prod(p)
    m = [n // i for i in p]
    inv_m = [gmpy2.invert(x, y) for x, y in zip(m, p)]
    return sum(x * y * z for x, y, z in zip(a, m, inv_m)) % n


print('Here is the flag:', chinese_remainder_theorem([2, 3, 5], [5, 11, 17]))
