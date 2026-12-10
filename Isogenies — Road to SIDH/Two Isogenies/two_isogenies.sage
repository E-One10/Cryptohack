p = 2 ** 18 * 3 ** 13 - 1
F.<i> = GF(p ** 2, modulus=[1, 0, 1])
E = EllipticCurve(F, [1, 0])
print('Here is the flag:', isogeny_codomain_from_kernel(E, E(i, 0)).j_invariant())
