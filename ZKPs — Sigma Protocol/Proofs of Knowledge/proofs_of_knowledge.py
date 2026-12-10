import json
import pwn
import random

server = pwn.remote('socket.cryptohack.org', 13425)
p = 0x1ed344181da88cae8dc37a08feae447ba3da7f788d271953299e5f093df7aaca987c9f653ed7e43bad576cc5d22290f61f32680736be4144642f8bea6f5bf55ef
q = 0xf69a20c0ed4465746e1bd047f57223dd1ed3fbc46938ca994cf2f849efbd5654c3e4fb29f6bf21dd6abb662e911487b0f9934039b5f20a23217c5f537adfaaf7
w = 0x5a0f15a6a725003c3f65238d5f8ae4641f6bf07ebf349705b7f1feda2c2b051475e33f6747f4c8dc13cd63b9dd9f0d0dd87e27307ef262ba68d21a238be00e83
_, r = server.recv(), random.randint(0, q)
server.sendline(json.dumps({'a': pow(2, r, p)}).encode())
e = json.loads(server.recv())['e']
server.sendline(json.dumps({'z': (r + e * w) % q}).encode())
print('Here is the flag:', json.loads(server.recv())['flag'])
