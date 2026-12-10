import bisect
import json
import pwn
from Cryptodome.Util.number import bytes_to_long, isPrime, long_to_bytes
from factordb.factordb import FactorDB

r = pwn.remote('socket.cryptohack.org', 13392)
x = '0e306561559aa787d00bc6f70bbdfe3404cf03659e704f8534c00ffb659c4c8740cc942feb2da115a3f4155cbb8607497386656d7d1f34a42059d78f5a8dd1ef'
y = '0e306561559aa787d00bc6f70bbdfe3404cf03659e744f8534c00ffb659c4c8740cc942feb2da115a3f415dcbb8607497386656d7d1f34a42059d78f5a8dd1ef'
z = 1
while True:
    xx = bytes_to_long(bytes.fromhex(x) + long_to_bytes(z))
    yy = bytes_to_long(bytes.fromhex(y) + long_to_bytes(z))
    if isPrime(xx) and not isPrime(yy):
        break
    z += 2
r.sendlineafter(b'\n', json.dumps({'option': 'sign', 'prime': xx}).encode())
sig = json.loads(r.recvline())['signature']
f = FactorDB(yy)
f.connect()
factors = f.get_factor_list()
r.sendline(json.dumps({'option': 'check', 'prime': yy, 'signature': sig, 'a': factors[bisect.bisect_left(factors, 26)]}).encode())
print('Here is the flag:', json.loads(r.recvline())['msg'].split()[-1])
