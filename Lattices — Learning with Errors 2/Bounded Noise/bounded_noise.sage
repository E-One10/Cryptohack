import ast
import json
from Cryptodome.Util.number import long_to_bytes


def arora_ge_attack(q, A, b, E):
    n, polys, s = len(A[0]), [], []
    pr = GF(q)[tuple(f'x{i}' for i in range(n))]
    for i in range(len(A)):
        p, inner = 1, sum(A[i][j] * pr.gens()[j] for j in range(n))
        for e in E:
            p *= (b[i] - inner - e)
        polys.append(p)
    G = pr.ideal(polys).groebner_basis()
    for p in G:
        if p.nvariables() == 1 and p.degree() == 1:
            s.append(int(-p.constant_coefficient()))
    return s if len(s) == n else None


q, data = 0x10001, json.load(open('output.txt'))
secret_key = arora_ge_attack(q, ast.literal_eval(data['A']), ast.literal_eval(data['b']), [0, 1])
flag = sum(secret_key[i] * q ^ i for i in range(len(secret_key)))
print('Here is the flag:', long_to_bytes(flag).decode())
