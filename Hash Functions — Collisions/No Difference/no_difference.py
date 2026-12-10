import json
import pwn

r = pwn.remote('socket.cryptohack.org', 13395)
r.sendlineafter(b'\n', json.dumps({'a': '50607180', 'b': '51617181'}).encode())
print('Here is the flag:', json.loads(r.recvline())['flag'].split()[-1])
