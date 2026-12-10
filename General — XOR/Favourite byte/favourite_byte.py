data = bytes.fromhex('73626960647f6b206821204f21254f7d694f7624662065622127234f726927756d')
print('Here is the flag:', ''.join(chr(i ^ data[0] ^ 99) for i in data))
