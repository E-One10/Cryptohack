import json
import pwn
import sympy


def miller_rabin(n, basis):
    if n < 4:
        return True
    if not n % 2:
        return False
    r, s = 0, n - 1
    while not s % 2:
        r += 1
        s //= 2
    for b in basis:
        x = pow(b, s, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def get_Sa(a):
    if a == 2:
        return {3, 5}
    R = set(quadratic_residues(a)) - {0}
    NR = set(range(1, a)) - R
    return {crt([r, 1], [a, 4]) for r in NR} | {crt([r, 3], [a, 4]) for r in (R if a % 4 == 3 else NR)}


def inter_k(a, Sa, k):
    return set.intersection(*[{inverse_mod(ki, 4 * a) * (x + ki - 1) % (4 * a) for x in Sa} for ki in k])


def find_coprime(s, a, b):
    while True:
        x = randint(a, b)
        if all(gcd(x, a) == 1 for a in s):
            return x


def generate_k(A, S):
    while True:
        k = [1]
        for _ in range(2):
            k.append(find_coprime(A + k, max(A), max(A) * 10))
        ksaks = []
        for a in A:
            ksak = inter_k(a, S[a], k)
            ksaks.append(sorted(list(ksak)))
        if all(l for l in ksaks):
            break
    return k, ksaks


def random_residues(ksaks):
    ksak, *ksaks = ksaks
    res = choice(ksak)
    try:
        return [res] + [choice([r for r in ksak if r % 4 == res % 4]) for ksak in ksaks]
    except IndexError:
        return None


def search_pseudo_prime(A, k, ksaks, bits):
    moduli = [4 * b for b in A] + k[1:]
    kinvs = [inverse_mod(-k[2], k[1]), inverse_mod(-k[1], k[2])]
    L = lcm(moduli)
    for _ in range(10000):
        residues = random_residues(ksaks)
        if residues is None:
            return None
        p0 = crt(residues + kinvs, moduli) + 2 ^ (bits // 3) // L * L
        for _ in range(100000):
            p0 += L
            if is_pseudoprime(p0):
                p1 = k[1] * (p0 - 1) + 1
                p2 = k[2] * (p0 - 1) + 1
                if is_pseudoprime(p1) and is_pseudoprime(p2) and miller_rabin(p0 * p1 * p2, A):
                    return p0 * p1 * p2, p0


def generate_pseudoprime(A, bits):
    S = {a: get_Sa(a) for a in A}
    while True:
        k, ksaks = generate_k(A, S)
        x = search_pseudo_prime(A, k, ksaks, bits)
        if x is None:
            continue
        return x


r = pwn.remote('socket.cryptohack.org', 13385)
x = generate_pseudoprime(list(sympy.primerange(64)), 600)
r.sendlineafter(b'\n', json.dumps({'prime': x[0], 'base': x[1]}).encode())
print('Here is the flag:', json.loads(r.recvline())['Response'].split()[-1])
