import hashlib
import requests

CHALLENGE = 'https://aes.cryptohack.org/passwords_as_keys'
encrypted_flag = requests.get(f'{CHALLENGE}/encrypt_flag/').json()['ciphertext']
dict_link = 'https://gist.githubusercontent.com/wchargin/8927565/raw/d9783627c731268fb2935a731a618aa8e95cf465/words'
words = requests.get(dict_link).text.splitlines()
for w in words:
    password_hash = hashlib.md5(w.encode()).hexdigest()
    FLAG = bytes.fromhex(requests.get(f'{CHALLENGE}/decrypt/{encrypted_flag}/{password_hash}/').json()['plaintext'])
    if b'crypto{' in FLAG:
        print('Keyword:', w)
        print('Here is the flag:', FLAG.decode())
        break
