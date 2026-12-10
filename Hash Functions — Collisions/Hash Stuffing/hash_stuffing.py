import json
import pwn

r = pwn.remote('socket.cryptohack.org', 13405)
r.sendlineafter(b': ', json.dumps({'m1': '00', 'm2': '00' + '1f' * 31}).encode())
print('Here is the flag:', json.loads(r.recvline())['flag'].split()[-1])
