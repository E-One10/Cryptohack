import json
import pwn
from Cryptodome.Util.number import bytes_to_long

r = pwn.remote('socket.cryptohack.org', 13375)
msg, e = b'VOTE FOR PEDRO', 3
x = mod(bytes_to_long(msg), 256 ^ (len(msg) + 1)).nth_root(e)
r.sendline(json.dumps({'option': 'vote', 'vote': hex(x)}).encode())
print('Here is the flag:', json.loads(r.recvlines(2)[1])['flag'])
