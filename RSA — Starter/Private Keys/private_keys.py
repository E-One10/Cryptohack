import gmpy2

p, q, e = 857504083339712752489993810777, 1029224947942998075080348647219, 65537
print('Here is the flag:', gmpy2.invert(e, (p - 1) * (q - 1)))
