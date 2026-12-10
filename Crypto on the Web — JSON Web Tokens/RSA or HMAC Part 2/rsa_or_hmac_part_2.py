import base64
import gmpy2
import hashlib
import jwt
import requests
import subprocess
from Cryptodome.PublicKey import RSA
from Cryptodome.Util.number import bytes_to_long
from pkcs1 import emsa_pkcs1_v15

CHALLENGE = 'https://web.cryptohack.org/rsa-or-hmac-2/'


def get_magic(username):
    header, payload, signature = requests.get(f'{CHALLENGE}/create_session/{username}/').json()['session'].split('.')
    sig = base64.urlsafe_b64decode(f'{signature}==')
    padded = bytes_to_long(emsa_pkcs1_v15.encode(f'{header}.{payload}'.encode(), len(sig), hash_class=hashlib.sha256))
    return pow(gmpy2.mpz(bytes_to_long(sig)), 65537) - padded


pkcs8_public_key = RSA.construct((int(gmpy2.gcd(get_magic(0), get_magic(1))), 65537)).export_key()
open('pkcs8_public_key.pem', 'wb').write(pkcs8_public_key)
subprocess.run(['openssl', 'rsa', '-in', 'pkcs8_public_key.pem', '-pubin', '-RSAPublicKey_out', '-out', 'pkcs1_public_key.pem'], capture_output=True)
pkcs1_public_key = open('pkcs1_public_key.pem').read()
token = jwt.encode({'username': 'admin', 'admin': True}, pkcs1_public_key, algorithm='HS256').decode()
FLAG = requests.get(f'{CHALLENGE}/authorise/{token}/').json()['response'].split()[-1]
print('Here is the flag:', FLAG)
