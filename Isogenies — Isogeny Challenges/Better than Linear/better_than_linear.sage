from sage.schemes.elliptic_curves.hom_velusqrt import EllipticCurveHom_velusqrt

p = 92935740571
F.<i> = GF(p ^ 2, modulus=[1, 0, 1])
E = EllipticCurve(F, [1, 0])
K = E(11428792286 * i + 6312697112, 78608501229 * i + 30552079595)
phi = EllipticCurveHom_velusqrt(E, K)
print('Here is the flag:', phi.codomain().j_invariant())
