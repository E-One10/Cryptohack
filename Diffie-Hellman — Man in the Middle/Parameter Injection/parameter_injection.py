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


r = pwn.remote('socket.cryptohack.org', 13371)
_, data = r.recv(), json.loads(r.recvline())
r.sendafter(b'Send to Bob: ', json.dumps({'p': data['p'], 'g': data['g'], 'A': '0x1'}).encode())
r.sendafter(b'Send to Alice: ', json.dumps({'B': '0x1'}).encode())
data = json.loads(r.recvline()[24:])
print('Here is the flag:', decrypt_flag(1, data['iv'], data['encrypted_flag']))
