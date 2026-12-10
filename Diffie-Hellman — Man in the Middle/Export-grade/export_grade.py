import hashlib
import json
import pwn
from Cryptodome.Cipher import AES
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


r = pwn.remote('socket.cryptohack.org', 13379)
r.sendafter(b'Send to Bob: ', json.dumps({'supported': ['DH64']}).encode())
r.sendafter(b'Send to Alice: ', json.dumps({'chosen': 'DH64'}).encode())
data = json.loads(r.recvline()[24:])
p, g, A = int(data['p'], 16), int(data['g'], 16), int(data['A'], 16)
B = int(json.loads(r.recvline()[22:])['B'], 16)
data = json.loads(r.recvline()[24:])
K = pow(B, discrete_log(p, A, g), p)
print('Here is the flag:', decrypt_flag(K, data['iv'], data['encrypted_flag']))
