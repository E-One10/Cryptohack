import json
import pwn
from Cryptodome.Util.number import long_to_bytes


def composite_modulus_gcd(a, b):
    return a.monic() if not b else composite_modulus_gcd(b, a % b)


def franklin_reiter(n, e, c1, c2, a1, a2, b1, b2):
    P.<x> = PolynomialRing(Zmod(n))
    return n - composite_modulus_gcd((a1 * x + b1) ** e - c1, (a2 * x + b2) ** e - c2).coefficients()[0]


r = pwn.remote('socket.cryptohack.org', 13386)
r.sendlineafter(b"Come back as much as you want! You'll never get my flag.\n",
                json.dumps({'option': 'get_flag'}).encode())
data1 = json.loads(r.recvline())
r.sendline(json.dumps({'option': 'get_flag'}).encode())
data2 = json.loads(r.recvline())
n, e, c1, [a1, b1] = data1['modulus'], 11, data1['encrypted_flag'], data1['padding']
c2, [a2, b2] = data2['encrypted_flag'], data2['padding']
print('Here is the flag:', long_to_bytes(franklin_reiter(n, e, c1, c2, a1, a2, b1, b2)).decode())
