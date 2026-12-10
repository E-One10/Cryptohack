import json
import pwn
import random

r = pwn.remote('socket.cryptohack.org', 13427)
_ = r.recv()
ey = json.loads(r.recvline())
e, y = ey['e'], ey['y']
p = 0x1ed344181da88cae8dc37a08feae447ba3da7f788d271953299e5f093df7aaca987c9f653ed7e43bad576cc5d22290f61f32680736be4144642f8bea6f5bf55ef
z = random.randint(1, p - 1)
a = pow(2, z, p) * pow(y, -e, p) % p
r.sendline(json.dumps({'a': a, 'z': z}).encode())
print('Here is the flag:', json.loads(r.recvline())['flag'])
