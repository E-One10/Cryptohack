import json
import pwn
from Cryptodome.Cipher import AES
from Cryptodome.Util.strxor import strxor

r = pwn.remote('socket.cryptohack.org', 13388)
r.sendlineafter(b'\n', json.dumps({'option': 'sign', 'message': ''}).encode())
sig, X = bytes.fromhex(json.loads(r.recvline())['signature']), b'admin=True'
forged_sig = strxor(AES.new(X + b'\x06' * 6, AES.MODE_ECB).encrypt(sig), sig)
r.sendline(json.dumps({'option': 'get_flag', 'message': '10' * 16 + X.hex(), 'signature': forged_sig.hex()}).encode())
print('Here is the flag:', json.loads(r.recvline())['flag'])
