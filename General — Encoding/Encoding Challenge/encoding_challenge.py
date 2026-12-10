import base64
import codecs
import json
import pwn
from Cryptodome.Util.number import long_to_bytes

r = pwn.remote('socket.cryptohack.org', 13377)
for _ in range(100):
    received = json.loads(r.recv())
    match received['type']:
        case 'base64':
            decoded = base64.b64decode(received['encoded']).decode()
        case 'hex':
            decoded = bytes.fromhex(received['encoded']).decode()
        case 'rot13':
            decoded = codecs.decode(received['encoded'], 'rot_13')
        case 'bigint':
            decoded = long_to_bytes(int(received['encoded'], 16)).decode()
        case _:
            decoded = ''.join(map(chr, received['encoded']))
    request = json.dumps({'decoded': decoded}).encode()
    r.sendline(request)
print('Here is the flag:', json.loads(r.recv())['flag'])
