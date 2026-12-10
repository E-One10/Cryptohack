import pyshark

packets = pyshark.FileCapture('cryptohack.org.pcapng', display_filter='ip.dst==178.62.74.206')
print('Here is the flag:', len(list(packets)))
