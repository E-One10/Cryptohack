p = 2 ** 18 * 3 ** 13 - 1
F.<i> = GF(p ** 2, modulus=[1, 0, 1])
E = EllipticCurve(F, [1, 0])
K = E(357834818388 * i + 53943911829, 46334220304 * i + 267017462655)
print('Here is the flag:', E.isogeny(K, algorithm='factored').codomain().j_invariant())
