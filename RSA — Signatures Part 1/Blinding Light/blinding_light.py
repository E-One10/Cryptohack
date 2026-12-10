import json
import pwn
from Cryptodome.Util.number import bytes_to_long, inverse

server = pwn.remote('socket.cryptohack.org', 13376)
server.sendline(json.dumps({'option': 'get_pubkey'}).encode())
recv = json.loads(server.recvlines(2)[1])
N, e, r, msg = int(recv['N'], 16), int(recv['e'], 16), 2, bytes_to_long(b'admin=True')
server.sendline(json.dumps({'option': 'sign', 'msg': hex(msg * pow(r, e, N) % N)[2:]}).encode())
s = int(json.loads(server.recvline())['signature'], 16)
server.sendline(json.dumps({'option': 'verify', 'msg': hex(msg)[2:], 'signature': hex(s * inverse(r, N) % N)}).encode())
print('Here is the flag:', json.loads(server.recvline())['response'])
