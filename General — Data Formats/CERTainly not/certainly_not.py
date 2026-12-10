from Cryptodome.PublicKey import RSA

with open('2048b-rsa-example-cert.der', 'rb') as f:
    n = RSA.import_key(f.read()).n
print('Here is the flag:', n)
