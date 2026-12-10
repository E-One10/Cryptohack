import requests

CHALLENGE = 'https://aes.cryptohack.org/symmetry'
encrypted_flag = requests.get(f'{CHALLENGE}/encrypt_flag/').json()['ciphertext']
FLAG = requests.get(f'{CHALLENGE}/encrypt/{encrypted_flag[32:]}/{encrypted_flag[:32]}/').json()['ciphertext']
print('Here is the flag:', bytes.fromhex(FLAG).decode())
