import hashlib
import json
import pwn
from Cryptodome.Cipher import AES
from Cryptodome.Util.number import isPrime
from Cryptodome.Util.Padding import unpad
from sympy.ntheory.residue_ntheory import discrete_log


def is_pkcs7_padded(message):
    padding = message[-message[-1]:]
    return all(i == len(padding) for i in padding)


def decrypt_flag(shared_secret, iv, ciphertext):
    key = hashlib.sha1(str(shared_secret).encode('ascii')).digest()[:16]
    cipher = AES.new(key, AES.MODE_CBC, bytes.fromhex(iv))
    plaintext = cipher.decrypt(bytes.fromhex(ciphertext))
    return (unpad(plaintext, 16) if is_pkcs7_padded(plaintext) else plaintext).decode()


r = pwn.remote('socket.cryptohack.org', 13378)
data = json.loads(r.recvline()[24:])
p, g, A, j, smooth_p = int(data['p'], 16), int(data['g'], 16), int(data['A'], 16), 2, 1
while smooth_p < p or not isPrime(smooth_p + 1):
    smooth_p *= j
    j += 1
smooth_p += 1
data = json.loads(r.recvlines(2)[1][24:])
r.sendlineafter(b'Bob connects to you, send him some parameters: ',
                json.dumps({'p': hex(smooth_p), 'g': hex(g), 'A': hex(A)}).encode())
B = int(json.loads(r.recvline()[17:])['B'], 16)
print('Here is the flag:', decrypt_flag(pow(A, discrete_log(smooth_p, B, g), p), data['iv'], data['encrypted']))
