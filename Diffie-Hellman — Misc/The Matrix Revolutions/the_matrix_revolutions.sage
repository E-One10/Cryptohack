import json
from Cryptodome.Cipher import AES
from Cryptodome.Hash import SHA256
from Cryptodome.Util.Padding import unpad


def ff_discrete_log(poly1, poly2, d):
    R.<xd> = PolynomialRing(GF(2 ^ d))
    return pari(poly2(xd).roots()[0][0]).fflog(pari(poly1(xd).roots()[0][0]))


def load_matrix(fname):
    data = open(fname, 'r').read().strip()
    rows = [list(map(int, row)) for row in data.splitlines()]
    return Matrix(GF(2), rows)


G = load_matrix('matrix_revolutions/generator.txt')
A, B = load_matrix('matrix_revolutions/alice.pub'), load_matrix('matrix_revolutions/bob.pub')
iv_enc = json.loads(open('matrix_revolutions/flag.enc', 'r').read())
g61, g89 = factor(G.charpoly())
a61, a89 = factor(A.charpoly())
P61, P89 = 2 ^ 61 - 1, 2 ^ 89 - 1
log61, log89 = ff_discrete_log(g61[0], a61[0], 61), ff_discrete_log(g89[0], a89[0], 89)
poss61, poss89 = [int(log61 * pow(2, i, P61)) for i in range(61)], [int(log89 * pow(2, i, P89)) for i in range(89)]
for p61 in poss61:
    for p89 in poss89:
        poss_alice = crt([p61, p89], [P61, P89])
        if is_prime(poss_alice) and G ^ poss_alice == A:
            shared_secret = B ^ poss_alice
            mat_str = ''.join(str(x) for row in shared_secret for x in row)
            key = SHA256.new(data=mat_str.encode()).digest()
            cipher = AES.new(key, AES.MODE_CBC, bytes.fromhex(iv_enc['iv']))
            print('Here is the flag:', unpad(cipher.decrypt(bytes.fromhex(iv_enc['ciphertext'])), 16).decode())
            break
