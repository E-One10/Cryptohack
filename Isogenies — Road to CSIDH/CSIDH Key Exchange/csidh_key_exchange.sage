from Cryptodome.Cipher import AES
from Cryptodome.Hash import SHA256
from Cryptodome.Util.Padding import unpad

ells = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67,
        71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139,
        149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199, 211, 223,
        227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283, 293,
        307, 311, 313, 317, 331, 337, 347, 349, 353, 359, 367, 373, 587]
p = 4 * prod(ells) - 1
F = GF(p)


def group_action(_key):
    e_list, A = _key['private'], _key['public']
    E = EllipticCurve(F, [0, A, 0, 1, 0]).short_weierstrass_model()
    if all(not e for e in e_list):
        return A
    while True:
        if all(not e for e in e_list):
            break
        x = F.random_element()
        while x.is_zero():
            x = F.random_element()
        r = F(x ** 3 + A * x ** 2 + x)
        s = kronecker_symbol(r, p)
        S = [i for i, e in enumerate(e_list) if sign(e) == s]
        if not S:
            continue
        if s == -1:
            E = E.quadratic_twist()
        while True:
            y = E.random_element()
            if not y.is_zero():
                break
        x, k = y.xy()[0], prod(ells[i] for i in S)
        P = E.lift_x(x)
        Q = (p + 1) // k * P
        for i in S:
            R = k // ells[i] * Q
            if R.is_zero():
                continue
            phi = E.isogeny(R)
            E, Q, k, e_list[i] = phi.codomain(), phi(Q), k // ells[i], e_list[i] - s
        if s == -1:
            E = E.quadratic_twist()
    return E.montgomery_model().a2()


a_priv = [-1, -2, -3, -3, -2, -3, -3, 0, 2, -1, 2, -1, -2, -3, 1, 2, 1, 2, 0, 0, 1, -1, 0, 2, -1, 0, 0, 0, 1, -1, -3, 1,
          -1, -3, -3, 2, 2, 1, -1, -1, 1, 0, 1, 1, 1, -2, 2, 2, -2, -2, 0, 0, 2, 0, -1, -3, -2, -2, 0, -1, -3, -1, -2,
          -3, -2, 2, 1, 1, -2, 0, 1, -1, -3, 2]
b_priv = [-1, -1, 0, 1, 2, 0, 2, -1, -3, 1, 0, -2, -2, 2, -1, -2, -3, -3, -3, 2, 2, 2, -2, -1, 1, -2, 0, -3, -1, 1, -1,
          -1, -3, -1, -2, 1, -1, -2, -3, 1, 0, -1, 1, 2, 2, 0, 0, -1, -2, -2, 1, -1, 1, 1, 1, 1, 0, 0, 0, -3, -2, -1, 2,
          0, -3, -2, 1, 1, -2, -1, -1, 2, 0, 1]
b_pub = group_action({'public': 0, 'private': b_priv})
shared_secret = group_action({'public': b_pub, 'private': a_priv})
key = SHA256.new(data=str(shared_secret).encode()).digest()
iv, ct = 'daf6cd181775664b099609789fb564c9', '3dd92e255c8e677f4a92226d09f56e2b2f567052ffd4f6f60200018454a83affc2e694c2bf2ad27da38f7f49b6e89928'
cipher = AES.new(key, AES.MODE_CBC, bytes.fromhex(iv))
print('Here is the flag:', unpad(cipher.decrypt(bytes.fromhex(ct)), 16).decode())
