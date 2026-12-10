import jwt
import requests

CHALLENGE = 'https://web.cryptohack.org/jwt-secrets'
encoded = jwt.encode({'username': 'admin', 'admin': True}, 'secret', algorithm='HS256')
FLAG = requests.get(f'{CHALLENGE}/authorise/{encoded}/').json()['response'].split()[-1]
print('Here is the flag:', FLAG)
