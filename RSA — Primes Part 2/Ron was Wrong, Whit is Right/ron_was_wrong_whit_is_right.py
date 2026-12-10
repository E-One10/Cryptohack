from Cryptodome.Cipher import PKCS1_OAEP
from Cryptodome.PublicKey import RSA
from Cryptodome.Util.number import inverse
from factordb.factordb import FactorDB

public_key = RSA.import_key(open(f'keys_and_messages/21.pem', 'rb').read())
f = FactorDB(public_key.n)
f.connect()
p, q = f.get_factor_list()
d = inverse(public_key.e, (p - 1) * (q - 1))
key = RSA.construct((public_key.n, public_key.e, d))
ciphertext = bytes.fromhex(open(f'keys_and_messages/21.ciphertext', 'r').read())
cipher = PKCS1_OAEP.new(key)
print('Here is the flag:', cipher.decrypt(ciphertext).decode().split()[0])
