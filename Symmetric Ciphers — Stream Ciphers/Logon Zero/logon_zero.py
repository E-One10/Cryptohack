import json
import pwn

r = pwn.remote('socket.cryptohack.org', 13399)
while True:
    for i in range(256):
        r.sendline(json.dumps({'option': 'reset_password', 'token': (bytes([i]) * 28).hex()}).encode())
        r.sendlineafter(b'}\n', json.dumps({'option': 'authenticate', 'password': ''}).encode())
        msg = json.loads(r.recvline())['msg']
        if 'crypto{' in msg:
            print('Here is the flag:', msg.split()[-1])
            exit()
    r.sendline(json.dumps({'option': 'reset_connection'}).encode())
