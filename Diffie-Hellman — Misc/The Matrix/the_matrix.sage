P, N, E, data, msg = 2, 50, 31337, open('flag.enc', 'r').read().strip(), ''
rows = [list(map(int, row)) for row in data.splitlines()]
ciphertext = Matrix(GF(P), rows)
mat = ciphertext ^ pow(E, -1, ciphertext.multiplicative_order())
for i in range(N):
    for j in range(N):
        msg += str(mat[j][i])
flag = b''.join(int(msg[i * 8:(i + 1) * 8], 2).to_bytes() for i in range(len(msg) // 8))
print('Here is the flag:', flag[:flag.index(b'}') + 1].decode())
