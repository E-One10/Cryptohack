def random_point_of_order(E, ell):
    while True:
        P = E.random_point()
        Q = E.order() // ell * P
        if Q.order() == ell:
            return Q


E = EllipticCurve(GF(419), [1, 0])
P = random_point_of_order(E, 3)
print('Here is the flag:', E.isogeny_codomain(P).quadratic_twist().montgomery_model().a2())
