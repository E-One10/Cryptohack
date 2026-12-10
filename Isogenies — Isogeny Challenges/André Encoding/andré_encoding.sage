import json


def order_of_element(elm):
    ord = M
    for prime, exp in prime_powers:
        for _ in range(exp):
            if elm ** (ord // prime) == 1:
                ord //= prime
            else:
                break
    return ord


p = 37 * 2 ** 64 * lcm(range(1, 256)) - 1
F.<i> = GF(p ^ 2, modulus=[1, 0, 1])
M = p + 1
prime_powers = [(p, e) for p, e in factor(M)]
ct, FLAG = json.load(open('output.txt', 'r')), ''
for c in ct:
    xP = F(c['P']['x'][0] + i * c['P']['x'][1])
    yP = F(c['P']['y'][0] + i * c['P']['y'][1])
    xQ = F(c['Q']['x'][0] + i * c['Q']['x'][1])
    yQ = F(c['Q']['y'][0] + i * c['Q']['y'][1])
    a = (yQ ** 2 - xQ ** 3 - yP ** 2 + xP ** 3) / (xQ - xP)
    b = yP ** 2 - xP ** 3 - a * xP
    E_prime = EllipticCurve(F, [a, b])
    FLAG += chr(M // (2 ** 64 * order_of_element(E_prime(xP, yP).weil_pairing(E_prime(xQ, yQ), M))))
print('Here is the flag:', FLAG)
