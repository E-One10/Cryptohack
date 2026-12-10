import gmpy2

p, q = 26513, 32321
print('Here is the flag:', min(gmpy2.gcdext(p, q)[1:]))
