import functools


def xor(*args):
    return functools.reduce(lambda x, y: bytes(c ^ d for c, d in zip(bytes.fromhex(x), bytes.fromhex(y))).hex(), args)


key1 = 'a6c8b6733c9b22de7bc0253266a3867df55acde8635e19c73313'
key2_key3 = 'c1545756687e7573db23aa1c3452a098b71a7fbf0fddddde5fc1'
flag_key1_key3_key2 = '04ee9855208a2cd59091d04767ae47963170d1660df7f56f5faf'
print('Here is the flag:', bytes.fromhex(xor(key1, key2_key3, flag_key1_key3_key2)).decode())
