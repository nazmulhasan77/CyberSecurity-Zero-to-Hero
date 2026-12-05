# Network Defense & Traffic Analysis

Defenders monitor network packets and flows to detect C2 (Command & Control) beacons, port scans, lateral movement, and data exfiltration.

---

## 1. Packet Analysis (Wireshark & tcpdump)
- **Detecting Port Scans**: High volume of `TCP SYN` packets without `ACK` (`tcp.flags.syn == 1 && tcp.flags.ack == 0`) or `ICMP Port Unreachable` responses.
- **Detecting C2 Beacons**: Periodic, fixed-interval outbound HTTPS/DNS connections to unusual or newly registered domains.
- **Detecting DNS Tunneling**: Unusually long or high-entropy subdomain queries (e.g., `aGVsbG8td29ybGQ.evil.com`), high volume of `TXT` queries.
- **Reconstructing Payloads**: Use *Follow TCP/HTTP Stream* in Wireshark or export transferred binaries via *File → Export Objects → HTTP/SMB*.

```bash
# Capture suspicious traffic on interface eth0
sudo tcpdump -i eth0 -nn "not port 22" -w incident.pcap
```

---

## 2. Firewalls, IDS & IPS
- **Stateful Firewall**: Tracks active connections and enforces allow/deny rules (including strict **egress filtering** to block reverse shells).
- **IDS (Intrusion Detection System)** vs **IPS (Intrusion Prevention System)**:
  - **IDS** (e.g., Zeek, Snort/Suricata in passive mode): Inspects traffic and generates alerts without blocking.
  - **IPS** (inline mode): Automatically drops malicious packets matching signatures or anomaly rules.
- **Zeek (formerly Bro)**: Generates structured network metadata logs (`conn.log`, `dns.log`, `http.log`, `ssl.log`) ideal for threat hunting.
