import requests

CHALLENGE = 'https://aes.cryptohack.org/block_cipher_starter'
encrypted_flag = requests.get(f'{CHALLENGE}/encrypt_flag/').json()['ciphertext']
FLAG = requests.get(f'{CHALLENGE}/decrypt/{encrypted_flag}/').json()['plaintext']
print('Here is the flag:', bytes.fromhex(FLAG).decode())
