import requests

CHALLENGE = 'https://aes.cryptohack.org/ctrime'
FLAG = b'crypto{CRIME'
base_length = len(requests.get(f'{CHALLENGE}/encrypt/{FLAG.hex()}/').json()['ciphertext'])
while True:
    for i in range(32, 127):
        length = len(requests.get(f'{CHALLENGE}/encrypt/{FLAG.hex() + hex(i)[2:]}/').json()['ciphertext'])
        if length == base_length:
            FLAG += bytes([i])
            if i == 125:
                print('Here is the flag:', FLAG.decode())
                exit()
            break
