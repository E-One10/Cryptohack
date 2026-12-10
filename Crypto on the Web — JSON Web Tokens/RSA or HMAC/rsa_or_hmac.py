import jwt
import requests

CHALLENGE = 'https://web.cryptohack.org/rsa-or-hmac'
pubkey = requests.get(f'{CHALLENGE}/get_pubkey/').json()['pubkey']
encoded = jwt.encode({'username': 'admin', 'admin': True}, pubkey, algorithm='HS256').decode()
FLAG = requests.get(f'{CHALLENGE}/authorise/{encoded}/').json()['response'].split()[-1]
print('Here is the flag:', FLAG)
