import json
import pwn
from Cryptodome.Util.number import long_to_bytes
from Cryptodome.Util.strxor import strxor

r = pwn.remote('socket.cryptohack.org', 13372)
_ = r.recv()
while True:
    r.sendline(json.dumps({'option': 'get_flag'}).encode())
    encrypted_flag = json.loads(r.recvline())['encrypted_flag']
    r.sendline(json.dumps({'option': 'encrypt_data', 'input_data': encrypted_flag}).encode())
    flag = bytes.fromhex(json.loads(r.recvline())['encrypted_data'])
    if flag.startswith(b'crypto{'):
        print('Here is the flag:', flag.decode())
        break
