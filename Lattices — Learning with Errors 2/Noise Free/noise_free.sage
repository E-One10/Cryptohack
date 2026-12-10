import json
import pwn

r = pwn.remote('socket.cryptohack.org', 13411)
_, n, q, AA, bb, flag = r.recv(), 64, 0x10001, [], [], ''
for _ in range(n):
    r.sendline(json.dumps({'option': 'encrypt', 'message': 0}).encode())
    recv = json.loads(r.recvline().decode())
    AA.append(vector(GF(q), eval(recv['A'])))
    bb.append(eval(recv['b']))
S = Matrix(GF(q), AA).inverse() * vector(GF(q), bb)
for i in range(32):
    r.sendline(json.dumps({'option': 'get_flag', 'index': i}).encode())
    recv = json.loads(r.recvline().decode())
    flag += chr(eval(recv["b"]) - vector(GF(q), eval(recv["A"])) * S)
print('Here is the flag:', flag)
