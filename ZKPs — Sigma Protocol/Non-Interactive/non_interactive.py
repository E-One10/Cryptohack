import hashlib
import json
import pwn
import random
from Cryptodome.Util.number import bytes_to_long

server = pwn.remote('socket.cryptohack.org', 13428)
_, _ = server.recv(), server.recv()
p = 0x1ed344181da88cae8dc37a08feae447ba3da7f788d271953299e5f093df7aaca987c9f653ed7e43bad576cc5d22290f61f32680736be4144642f8bea6f5bf55ef
q = 0xf69a20c0ed4465746e1bd047f57223dd1ed3fbc46938ca994cf2f849efbd5654c3e4fb29f6bf21dd6abb662e911487b0f9934039b5f20a23217c5f537adfaaf7
w = 0xdb968f9220c879b58b71c0b70d54ef73d31b1627868921dfc25f68b0b9495628b5a0ea35a80d6fd4f2f0e452116e125dc5e44508b1aaec89891dddf9a677ddc0
r = random.randint(1, q - 1)
a = pow(2, r, p)
e = bytes_to_long(hashlib.sha512(str(a).encode()).digest()) % 2 ** 511
server.sendline(json.dumps({'a': a, 'z': (r + e * w) % q}).encode())
print('Here is the flag:', json.loads(server.recvline())['flag'])
