from pathlib import Path
import shutil, subprocess

p = Path(__file__).resolve().parents[1] / "challenge/queries.pcap"
if shutil.which("tshark"):
    raw = subprocess.check_output(["tshark", "-r", str(p), "-Y", "dns", "-T", "fields", "-e", "dns.qry.name"], text=True)
    names = [line for line in raw.splitlines() if line]
else:  # запасной путь без tshark — через scapy
    from scapy.all import rdpcap, DNSQR
    names = [pk[DNSQR].qname.decode().rstrip(".") for pk in rdpcap(str(p)) if pk.haslayer(DNSQR)]
parts = [n.split(".", 1)[0] for n in names]
print(bytes.fromhex("".join(parts)).decode())
