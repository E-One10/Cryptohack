from sympy.ntheory.residue_ntheory import quadratic_residues, sqrt_mod

p, ints = 29, [14, 6, 11]
x = list(filter(lambda i: i in quadratic_residues(p), ints))[0]
print('Here is the flag:', sqrt_mod(x, p))
