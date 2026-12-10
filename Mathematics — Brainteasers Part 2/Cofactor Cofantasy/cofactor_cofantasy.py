import json
import pwn
import time


def send_and_receive(i):
    r.sendline(json.dumps({'option': 'get_bit', 'i': str(i)}).encode())
    return json.loads(r.recvline().decode())


r = pwn.remote('socket.cryptohack.org', 13398)
_, i, flag = r.recv(), 0, ''
while True:
    t1 = time.time()
    for _ in range(10):
        recv = send_and_receive(i)
        if 'error' in recv:
            print('Here is the flag:', bytes(int(flag[j:j + 8][::-1], 2) for j in range(0, i, 8)).decode())
            exit(0)
    t2 = time.time()
    flag += str(int((t2 - t1) > 1))
    i += 1
