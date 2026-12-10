import gmpy2
import re
from Cryptodome.Util.number import long_to_bytes

with open('output.txt', 'r') as f:
    ct = int(re.findall(r'\d+', f.read())[2])
print('Here is the flag:', long_to_bytes(gmpy2.iroot(ct, 3)[0]).decode())
