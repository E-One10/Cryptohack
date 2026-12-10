import pyshark

cap = pyshark.FileCapture('cryptohack.org.pcapng')
print('Here is the flag:', cap[11].tls.handshake_random.replace(':', ''))
