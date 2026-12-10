import json
import numpy as np
import pwn

r = pwn.remote('socket.cryptohack.org', 13412)
r.recvline()
A, b, FLAG = [], [], ''
for _ in range(512):
    r.sendline(json.dumps({'option': 'encrypt', 'message': 0}).encode())
    data = json.loads(r.recvline())
    A.append(np.array(eval(data['A'])))
    b.append(int(data['b']))
S = np.linalg.lstsq(np.vstack(A), np.array(b))[0]
for i in range(46):
    r.sendline(json.dumps({'option': 'get_flag', 'index': i}).encode())
    data = json.loads(r.recvline())
    val = int(data['b']) - np.array(eval(data['A'])) @ S
    FLAG += chr(round(val / 23))
print('Here is the flag:', FLAG)
