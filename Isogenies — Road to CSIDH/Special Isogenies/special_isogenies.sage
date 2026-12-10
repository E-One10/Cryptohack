from sage.schemes.elliptic_curves.ell_field import point_of_order

E = EllipticCurve(GF(419), [1, 0])
P = point_of_order(E, 5)
print('Here is the flag:', E.isogeny_codomain(P).montgomery_model().a2())
