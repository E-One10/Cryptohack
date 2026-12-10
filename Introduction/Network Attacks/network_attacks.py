import json
import pwn


def json_recv():
    line = r.readline()
    return json.loads(line.decode())


def json_send(hsh):
    request = json.dumps(hsh).encode()
    r.sendline(request)


r = pwn.remote('socket.cryptohack.org', 11112)
print(r.readline())
print(r.readline())
print(r.readline())
print(r.readline())
request = {
    'buy': 'flag'
}
json_send(request)
response = json_recv()
print('Here is the flag:', response['flag'])
