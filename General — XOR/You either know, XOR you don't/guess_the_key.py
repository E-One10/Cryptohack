data = bytes.fromhex('0e0b213f26041e480b26217f27342e175d0e070a3c5b103e2526217f27342e175d0e077e263451150104')
for i, v in enumerate(zip(b'crypto{', data)):
    print(f'key [{i}] = {chr(v[0] ^ v[1])}')
