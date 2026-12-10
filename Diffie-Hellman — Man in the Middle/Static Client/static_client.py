import hashlib
import json
import pwn
from Cryptodome.Cipher import AES
from Cryptodome.Util.Padding import unpad


def is_pkcs7_padded(message):
    padding = message[-message[-1]:]
    return all(i == len(padding) for i in padding)


def decrypt_flag(shared_secret, iv, ciphertext):
    key = hashlib.sha1(str(shared_secret).encode('ascii')).digest()[:16]
    cipher = AES.new(key, AES.MODE_CBC, bytes.fromhex(iv))
    plaintext = cipher.decrypt(bytes.fromhex(ciphertext))
    return (unpad(plaintext, 16) if is_pkcs7_padded(plaintext) else plaintext).decode()


r = pwn.remote('socket.cryptohack.org', 13373)
data = json.loads(r.recvline()[24:])
iv_enc = json.loads(r.recvlines(2)[1][24:])
r.sendlineafter(b'Bob connects to you, send him some parameters: ',
                json.dumps({'p': data['p'], 'g': data['A'], 'A': '0x1'}).encode())
B = int(json.loads(r.recvline()[17:])['B'], 16)
print('Here is the flag:', decrypt_flag(B, iv_enc['iv'], iv_enc['encrypted']))
