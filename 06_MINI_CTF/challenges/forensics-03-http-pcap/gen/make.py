"""Делает PCAP с HTTP-трафиком; в одном ответе — zip с флагом в комментарии."""
import io, os, zipfile
from scapy.all import IP, TCP, Raw, wrpcap
here = os.path.dirname(os.path.abspath(__file__))
buf = io.BytesIO()
with zipfile.ZipFile(buf, "w") as z:
    z.writestr("report.txt", "Quarterly report: nothing to see here.\n")
    z.comment = b"f13{export_objects_saves_time}"
zipdata = buf.getvalue()
pkts, seq = [], 1000
def conv(cport, path, ctype, body):
    global seq
    req = f"GET {path} HTTP/1.1\r\nHost: files.local\r\nUser-Agent: curl/8.5\r\n\r\n".encode()
    resp = f"HTTP/1.1 200 OK\r\nContent-Type: {ctype}\r\nContent-Length: {len(body)}\r\n\r\n".encode() + body
    c, s = IP(src="10.0.0.5", dst="10.0.0.80"), IP(src="10.0.0.80", dst="10.0.0.5")
    pkts.extend([
        c/TCP(sport=cport, dport=80, flags="S", seq=seq),
        s/TCP(sport=80, dport=cport, flags="SA", seq=5000, ack=seq+1),
        c/TCP(sport=cport, dport=80, flags="A", seq=seq+1, ack=5001),
        c/TCP(sport=cport, dport=80, flags="PA", seq=seq+1, ack=5001)/Raw(req),
        s/TCP(sport=80, dport=cport, flags="PA", seq=5001, ack=seq+1+len(req))/Raw(resp),
        c/TCP(sport=cport, dport=80, flags="FA", seq=seq+1+len(req), ack=5001+len(resp)),
    ])
    seq += 10000
conv(40001, "/index.html", "text/html", b"<html><body>Intranet</body></html>")
conv(40002, "/favicon.ico", "image/x-icon", b"\x00\x00\x01\x00" + b"\x00" * 60)
conv(40003, "/backup/q3.zip", "application/zip", zipdata)
conv(40004, "/flag.txt", "text/plain", b"f13{nope_not_this_one}")  # приманка
wrpcap(os.path.join(here, "..", "challenge", "capture.pcap"), pkts)
