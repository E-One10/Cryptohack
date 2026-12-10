import hashlib
import json
import pwn
from Cryptodome.Cipher import AES
from Cryptodome.Util.number import inverse
from Cryptodome.Util.Padding import unpad


def is_pkcs7_padded(message):
    padding = message[-message[-1]:]
    return all(i == len(padding) for i in padding)


def decrypt_flag(shared_secret, iv, ciphertext):
    key = hashlib.sha1(str(shared_secret).encode('ascii')).digest()[:16]
    cipher = AES.new(key, AES.MODE_CBC, bytes.fromhex(iv))
    plaintext = cipher.decrypt(bytes.fromhex(ciphertext))
    return (unpad(plaintext, 16) if is_pkcs7_padded(plaintext) else plaintext).decode()


r = pwn.remote('socket.cryptohack.org', 13380)
data = json.loads(r.recvline()[24:])
p, g, A = int(data['p'], 16), int(data['g'], 16), int(data['A'], 16)
B = int(json.loads(r.recvline()[22:])['B'], 16)
data = json.loads(r.recvline()[24:])
print('Here is the flag:', decrypt_flag(A * B * inverse(g, p) % p, data['iv'], data['encrypted']))
