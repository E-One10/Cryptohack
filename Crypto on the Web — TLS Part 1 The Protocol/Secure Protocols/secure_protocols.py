import ssl
from OpenSSL import crypto

cert = ssl.get_server_certificate(('tls1.cryptohack.org', 443))
x509_certificate = crypto.load_certificate(crypto.FILETYPE_PEM, cert)
print('Here is the flag:', x509_certificate.get_issuer().O)
