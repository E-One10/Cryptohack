def random_point_of_order(E, ell):
    while True:
        P = E.random_point()
        Q = E.order() // ell * P
        if Q.order() == ell:
            return Q


E = EllipticCurve(GF(419), [1, 0])
for i in [3] * 2 + [5] * 3 + [7] * 4:
    P = random_point_of_order(E, i)
    E = E.isogeny_codomain(P)
print('Here is the flag:', E.montgomery_model().a2())
