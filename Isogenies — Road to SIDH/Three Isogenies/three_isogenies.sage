p = 2 ** 18 * 3 ** 13 - 1
F.<i> = GF(p ** 2, modulus=[1, 0, 1])
E = EllipticCurve(F, [1, 0])
K = E(483728976, 174842350631)
print('Here is the flag:', isogeny_codomain_from_kernel(E, [K, K * 2]).j_invariant())
