import io, os, re, zipfile
from scapy.all import rdpcap, Raw, TCP
here = os.path.dirname(os.path.abspath(__file__))
for p in rdpcap(os.path.join(here, "..", "challenge", "capture.pcap")):
    if p.haslayer(Raw) and p[TCP].sport == 80:
        body = bytes(p[Raw]).split(b"\r\n\r\n", 1)[1]
        if body[:2] == b"PK":                               # в ответе лежит zip
            print("zip comment:", zipfile.ZipFile(io.BytesIO(body)).comment.decode())
