import base64
import requests

CHALLENGE = 'https://web.cryptohack.org/no-way-jose'
header = base64.b64encode(b'{"typ":"JWT","alg":"none"}').decode()
payload = base64.b64encode(b'{"username":"admin","admin":true}').decode()
signature = requests.get(f'{CHALLENGE}/create_session/admin/').json()['session'].split('.')[2]
token = f'{header}.{payload}.{signature}'
FLAG = requests.get(f'{CHALLENGE}/authorise/{token}/').json()['response'].split()[-1]
print('Here is the flag:', FLAG)
