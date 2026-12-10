import json
import pwn
from Cryptodome.Util.number import bytes_to_long
from pkcs1 import emsa_pkcs1_v15

r = pwn.remote('socket.cryptohack.org', 13391)
msg = 'I am Malloryown CryptoHack.org'
r.sendline(json.dumps({'option': 'get_signature'}).encode())
signature, digest = int(json.loads(r.recvlines(2)[1])['signature'], 16), bytes_to_long(emsa_pkcs1_v15.encode(msg.encode(), 256))
r.sendline(json.dumps({'option': 'verify', 'msg': msg, 'e': '0x1', 'N': hex(signature - digest)}).encode())
print('Here is the flag:', json.loads(r.recvline())['msg'].split()[-1])
