import json
from Cryptodome.Cipher import AES
from Cryptodome.Hash import SHA256
from Cryptodome.Util.Padding import unpad

P, N = 13322168333598193507807385110954579994440518298037390249219367653433362879385570348589112466639563190026187881314341273227495066439490025867330585397455471, 30
data = open('matrix_reloaded/generator.txt', 'r').read().strip()
rows = [list(map(int, row.split(' '))) for row in data.splitlines()]
g, p = Matrix(GF(P), rows).jordan_form(transformation=True)
vw = json.loads(open('matrix_reloaded/output.txt', 'r').read())
a, b = p.inverse() * vector(GF(P), vw['v']), p.inverse() * vector(GF(P), vw['w'])
SECRET = g[N - 2][N - 2] * (b[N - 2] - a[N - 2] * b[N - 1] / a[N - 1]) / b[N - 1]
KEY = SHA256.new(data=str(SECRET).encode()).digest()
iv_enc = json.loads(open('matrix_reloaded/flag.enc', 'r').read())
cipher = AES.new(KEY, AES.MODE_CBC, bytes.fromhex(iv_enc['iv']))
print('Here is the flag:', unpad(cipher.decrypt(bytes.fromhex(iv_enc['ciphertext'])), 16).decode())
