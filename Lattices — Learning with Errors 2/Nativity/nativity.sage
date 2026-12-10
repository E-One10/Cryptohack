import numpy as np
from Cryptodome.Util.number import long_to_bytes

pk = [list(map(int, i.split())) for i in open('public_key.txt').readlines()]
ct = [list(map(int, i.split())) for i in open('ciphertexts.txt').readlines()]
sk = np.array([int(i) for i in Matrix(GF(2), pk).left_kernel()[1]])
print('Here is the flag:', long_to_bytes(int(''.join(str(sk.dot(c) & 1) for c in ct), 2)).decode())
