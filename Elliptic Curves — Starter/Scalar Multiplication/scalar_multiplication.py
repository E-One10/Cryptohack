from pyec.curve import ShortWCurve

curve = ShortWCurve(497, 1768, 9739)
p = curve.create_point(2339, 2213)
q = curve.scalar_mult(p, 7863).to_affine()
print('Here is the flag: crypto{', q.x, ',', q.y, '}', sep='')
