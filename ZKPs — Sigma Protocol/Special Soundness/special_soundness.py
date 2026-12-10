import json
import pwn
import random
from Cryptodome.Util.number import long_to_bytes

r = pwn.remote('socket.cryptohack.org', 13426)
_, _ = r.recv(), r.recv()
e = random.randint(0, 2 ** 511 - 1)
r.sendline(json.dumps({'e': e}).encode())
z = json.loads(r.recvline())['z']
_ = r.recv()
e2 = random.randint(0, 2 ** 511 - 1)
r.sendline(json.dumps({'e': e2}).encode())
z2 = json.loads(r.recvline())['z2']
q = 0xf69a20c0ed4465746e1bd047f57223dd1ed3fbc46938ca994cf2f849efbd5654c3e4fb29f6bf21dd6abb662e911487b0f9934039b5f20a23217c5f537adfaaf7
flag = long_to_bytes((z - z2) * pow(e - e2, -1, q) % q)
print('Here is the flag:', flag[:flag.index(b'}') + 1].decode())
