from pyec.curve import ShortWCurve

curve = ShortWCurve(497, 1768, 9739)
p = curve.create_point(493, 5564)
q = curve.create_point(1539, 4742)
r = curve.create_point(4403, 5202)
s = curve.add(curve.add(curve.add(p, p), q), r).to_affine()
print('Here is the flag: crypto{', s.x, ',', s.y, '}', sep='')
