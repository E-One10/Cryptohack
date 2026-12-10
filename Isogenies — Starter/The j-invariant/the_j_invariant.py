import gmpy2

a, b, p = 145, 49, 163
j = 6912 * a ** 3 * gmpy2.invert(4 * a ** 3 + 27 * b * b, p) % p
print('Here is the flag:', j)
