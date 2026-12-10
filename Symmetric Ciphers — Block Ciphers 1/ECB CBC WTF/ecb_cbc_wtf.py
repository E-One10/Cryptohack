import requests
from Cryptodome.Util.strxor import strxor

CHALLENGE = 'https://aes.cryptohack.org/ecbcbcwtf'
encrypted_flag, FLAG = requests.get(f'{CHALLENGE}/encrypt_flag/').json()['ciphertext'], bytearray()
for i in range(1, len(encrypted_flag) // 32):
    ecb_decrypted = requests.get(f'{CHALLENGE}/decrypt/{encrypted_flag[i * 32:(i + 1) * 32]}/').json()['plaintext']
    FLAG += strxor(bytes.fromhex(encrypted_flag[(i - 1) * 32:i * 32]), bytes.fromhex(ecb_decrypted))
print('Here is the flag:', FLAG.decode())
