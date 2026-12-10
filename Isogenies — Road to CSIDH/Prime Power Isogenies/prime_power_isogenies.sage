E = EllipticCurve(GF(419), [1, 0])
print('Here is the flag:', len(E.isogeny_ell_graph(7).vertices()))
