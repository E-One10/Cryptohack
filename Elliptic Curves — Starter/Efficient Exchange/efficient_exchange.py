import hashlib
from Cryptodome.Cipher import AES
from Cryptodome.Util.Padding import unpad
from pyec.curve import ShortWCurve
from sympy.ntheory.residue_ntheory import sqrt_mod


def is_pkcs7_padded(message):
    padding = message[-message[-1]:]
    return all(i == len(padding) for i in padding)


def decrypt_flag(shared_secret, iv, ciphertext):
    key = hashlib.sha1(str(shared_secret).encode('ascii')).digest()[:16]
    cipher = AES.new(key, AES.MODE_CBC, bytes.fromhex(iv))
    plaintext = cipher.decrypt(bytes.fromhex(ciphertext))
    return (unpad(plaintext, 16) if is_pkcs7_padded(plaintext) else plaintext).decode('ascii')


a, b, p, x_qa, n_b = 497, 1768, 9739, 4726, 6534
IV = 'cd9da9f1c60925922377ea952afc212c'
encrypted_flag = 'febcbe3a3414a730b125931dccf912d2239f3e969c4334d95ed0ec86f6449ad8'
curve = ShortWCurve(a, b, p)
y_qa = sqrt_mod(x_qa ** 3 + a * x_qa + b, p)
q_a = curve.create_point(x_qa, y_qa)
s = curve.scalar_mult(q_a, n_b).to_affine()
print('Here is the flag:', decrypt_flag(s.x, IV, encrypted_flag))
