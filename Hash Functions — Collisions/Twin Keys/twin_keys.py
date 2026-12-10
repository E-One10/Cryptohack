import json
import pwn

r = pwn.remote('socket.cryptohack.org', 13397)
m1 = '43727970746f4861636b205365637572652053616665300a08de6e639eb76baa3f782925580a654ad735580c928d0e6936fecd35ebd5ac2d6bc4608b6e55239ddee23a8ae2c6bdcdf57745c78aef60b46903e9b3eb4e128ad05ab9f459839ccd8374ca53aa802edd2cba35bf081d2b7ae96e70787c391cf11bcc226565219236'
m2 = '43727970746f4861636c205365637572652053616665300a08de6e639eb76baa3f782925580a654ad735580c928d0e6936fecd35ebd5ac2d6bc4608b6e55239ddee23a8ae2c6bdcdf57645c78aef60b46903e9b3eb4e128ad05ab9f459839ccd8374ca53aa802edd2cba35bf081d2b7ae96e70787c391cf11bcc226565219236'
r.sendlineafter(b'\n', json.dumps({'option': 'insert_key', 'key': m1}).encode())
r.sendlineafter(b'\n', json.dumps({'option': 'insert_key', 'key': m2}).encode())
r.sendlineafter(b'\n', json.dumps({'option': 'unlock'}).encode())
print('Here is the flag:', json.loads(r.recvline())['msg'].split()[-1][2:-1])
