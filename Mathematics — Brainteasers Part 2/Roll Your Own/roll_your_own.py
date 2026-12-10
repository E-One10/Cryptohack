import json
import pwn

r = pwn.remote('socket.cryptohack.org', 13403)
q = int(r.recvline()[18:-2], 16)
r.sendlineafter(b'Send integers (g,n) such that pow(g,q,n) = 1: ',
                json.dumps({'g': hex(q + 1), 'n': hex(q * q)}).encode())
h = int(r.recvline()[26:-2], 16)
r.sendlineafter(b'What is my private key: ', json.dumps({'x': hex((h - 1) // q)}).encode())
print('Here is the flag:', json.loads(r.recvline())['flag'])
