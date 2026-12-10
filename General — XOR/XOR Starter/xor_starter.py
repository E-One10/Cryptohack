new_string = ''.join(chr(ord(c) ^ 13) for c in 'label')
print('Here is the flag:', f'crypto\u007b{new_string}\u007d')
