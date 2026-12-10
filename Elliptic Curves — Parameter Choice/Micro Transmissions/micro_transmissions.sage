import hashlib
from Cryptodome.Cipher import AES
from Cryptodome.Util.Padding import unpad

p = 99061670249353652702595159229088680425828208953931838069069584252923270946291
E = EllipticCurve(GF(p), [1, 4])
G = E(43190960452218023575787899214023014938926631792651638044680168600989609069200,
      20971936269255296908588589778128791635639992476076894152303569022736123671173)
A = E.lift_x(87360200456784002948566700858113190957688355783112995047798140117594305287669)
B = E.lift_x(6082896373499126624029343293750138460137531774473450341235217699497602895121)
factors, dlogs, m = [], [], 1
for prime, exp in factor(G.order()):
    if m >= 2 ** 64:
        break
    f = prime ** exp
    factors.append(f)
    t = G.order() // f
    dlogs.append((t * A).log(-t * G))
    m *= f
shared_secret = (crt(dlogs, factors) * B).xy()[0]
key = hashlib.sha1(str(shared_secret).encode('ascii')).digest()[:16]
iv, encrypted_flag = 'ceb34a8c174d77136455971f08641cc5', 'b503bf04df71cfbd3f464aec2083e9b79c825803a4d4a43697889ad29eb75453'
cipher = AES.new(key, AES.MODE_CBC, bytes.fromhex(iv))
print('Here is the flag:', unpad(cipher.decrypt(bytes.fromhex(encrypted_flag)), 16).decode())
