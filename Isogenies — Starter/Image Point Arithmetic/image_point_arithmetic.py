from pyec.curve import ShortWCurve

px, py, qx, qy, p = 48622, 27709, 9460, 13819, 63079
a = (qy ** 2 - qx ** 3 - py ** 2 + px ** 3) * pow(qx - px, -1, p) % p
b = (py ** 2 - px ** 3 - a * px) % p
curve = ShortWCurve(a, b, p)
P = curve.create_point(px, py)
Q = curve.create_point(qx, qy)
print('Here is the flag:', curve.add(P, Q).to_affine().x)
