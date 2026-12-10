data = bytes.fromhex('0e0b213f26041e480b26217f27342e175d0e070a3c5b103e2526217f27342e175d0e077e263451150104')
key = 'myXORkey'
print('Here is the flag:', ''.join(chr(v ^ ord(key[i % len(key)])) for i, v in enumerate(data)))
