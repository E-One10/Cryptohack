import json
import pwn
from Cryptodome.Util.number import long_to_bytes

r = pwn.remote('socket.cryptohack.org', 13429)
_, _, e = r.recv(), r.recv(), 2 ** 768
r.sendline(json.dumps({'e': e}).encode())
z = json.loads(r.recvline())['z']
flag = long_to_bytes(z // e)
print('Here is the flag:', flag[:flag.index(b'}') + 1].decode())
