import json
import pwn

r = pwn.remote('socket.cryptohack.org', 13374)
r.sendlineafter(b'\n', json.dumps({'option': 'get_secret'}).encode())
msg = json.loads(r.recvline())['secret']
r.sendline(json.dumps({'option': 'sign', 'msg': msg}).encode())
print('Here is the flag:', bytes.fromhex(json.loads(r.recvline())['signature'][2:]).decode().split()[-1])
