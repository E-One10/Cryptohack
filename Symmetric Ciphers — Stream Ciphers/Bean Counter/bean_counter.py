import os
import requests
from Cryptodome.Util.strxor import strxor

CHALLENGE = 'https://aes.cryptohack.org/bean_counter'
FILENAME = 'bean_flag.png'
encrypted_image = requests.get(f'{CHALLENGE}/encrypt/').json()['encrypted']
out = bytes.fromhex('89504e470d0a1a0a0000000d49484452')
keystream = strxor(out, bytes.fromhex(encrypted_image[:32]))
for i in range(32, len(encrypted_image), 32):
    chunk = bytes.fromhex(encrypted_image[i:i + 32])
    out += strxor(chunk, keystream[:len(chunk)])
with open(FILENAME, 'wb') as f:
    f.write(out)
os.startfile(FILENAME)
