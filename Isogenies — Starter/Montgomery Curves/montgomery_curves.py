from sympy.abc import x
from sympy.ntheory.residue_ntheory import polynomial_congruence, sqrt_mod

a, b, p = 312589632, 654443578, 1912812599
alpha = polynomial_congruence(x ** 3 + a * x + b, p)[0]
s = pow(sqrt_mod(3 * alpha ** 2 + a, p), -1, p)
print('Here is the flag:', 3 * alpha * s % p)
