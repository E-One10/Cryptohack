import hashlib
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

E = EllipticCurve(GF(310717010502520989590157367261876774703), [2, 3])
G = E(179210853392303317793440285562762725654, 105268671499942631758568591033409611165)
public = E(280810182131414898730378982766101210916, 291506490768054478159835604632710368904)
B = E(272640099140026426377756188075937988094, 51062462309521034358726608268084433317)
shared_secret = (B * public.log(G)).x()
key = hashlib.sha1(str(shared_secret).encode('ascii')).digest()[:16]
iv, encrypted_flag = '07e2628b590095a5e332d397b8a59aa7', '8220b7c47b36777a737f5ef9caa2814cf20c1c1ef496ec21a9b4833da24a008d0870d3ac3a6ad80065c138a2ed6136af'
cipher = AES.new(key, AES.MODE_CBC, bytes.fromhex(iv))
print('Here is the flag:', unpad(cipher.decrypt(bytes.fromhex(encrypted_flag)), 16).decode())
