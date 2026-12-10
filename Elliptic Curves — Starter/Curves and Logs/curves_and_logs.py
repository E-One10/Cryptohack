import hashlib
from pyec.curve import ShortWCurve

curve = ShortWCurve(497, 1768, 9739)
q_a = curve.create_point(815, 3190)
x = curve.scalar_mult(q_a, 1829).to_affine().x
print('Here is the flag: crypto{', hashlib.sha1(str(x).encode()).hexdigest(), '}', sep='')
