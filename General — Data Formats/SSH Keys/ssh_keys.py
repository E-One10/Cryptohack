from Cryptodome.PublicKey import RSA

with open('bruce_rsa.pub', 'rb') as f:
    n = RSA.import_key(f.read()).n
print('Here is the flag:', n)
