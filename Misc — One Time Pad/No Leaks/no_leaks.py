import base64
import json
import pwn


def get_ciphertext():
    while True:
        r.sendline(json.dumps({'msg': 'request'}).encode())
        recv = json.loads(r.recvline())
        if 'ciphertext' in recv:
            return base64.b64decode(recv['ciphertext'])


r = pwn.remote('socket.cryptohack.org', 13370)
_, candidates = r.recv(), [set(range(32, 127)) for _ in range(12)]
while any(len(c) > 1 for c in candidates):
    ciphertext = get_ciphertext()
    for i in range(7, 19):
        candidates[i - 7].discard(ciphertext[i])
print('Here is the flag:', 'crypto{' + b''.join(map(bytes, candidates)).decode() + '}')
