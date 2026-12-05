# Active Reconnaissance & Network Scanning

Active reconnaissance interacts directly with target hosts to identify live systems, open TCP/UDP ports, running software versions, operating systems, and potential misconfigurations.

---

## 1. Host Discovery (Finding Live Targets)
Before scanning ports, identify which IPs are online:
```bash
nmap -sn 10.10.10.0/24           # Ping sweep (ICMP + ARP on local LAN)
nmap -sn -Pn 10.10.10.0/24       # Skip ping if ICMP is blocked by firewall
arp-scan -l                      # Fast Layer-2 ARP discovery on local subnet
```

---

## 2. Systematic Nmap Scanning Workflow
Always scan in stages so you get fast feedback first without missing high ports:
```bash
# Stage 1: Fast top-1000 TCP SYN scan
nmap -sS -T4 --min-rate 1000 -oN initial.nmap 10.10.10.10

# Stage 2: Full 65,535 TCP port scan
nmap -p- -T4 --min-rate 2000 -oN allports.nmap 10.10.10.10

# Stage 3: Deep service version, default NSE scripts & OS detection on open ports
nmap -p 22,80,445,8080 -sC -sV -O -oA detailed 10.10.10.10

# Stage 4: Top UDP ports (DNS 53, SNMP 161, TFTP 69, NTP 123)
sudo nmap -sU --top-ports 20 -sV 10.10.10.10
```

### Understanding Port States
- **open**: Application is actively accepting TCP/UDP connections.
- **closed**: Port is reachable, but no service is listening (host responded with RST).
- **filtered**: A firewall/packet filter is dropping probes (no response or ICMP unreachable).

---

## 3. Service-Specific Enumeration Checklist
Once Nmap reveals open ports, enumerate each service deeper:

- **HTTP / HTTPS (`80`, `443`, `8080`, `8443`)**:
  - Check response headers (`curl -I`), `robots.txt`, `sitemap.xml`, SSL cert (`openssl s_client`).
  - Fingerprint tech stack (`whatweb`, `wappalyzer`).
  - Brute-force directories & vhosts (`gobuster`, `ffuf`).
- **SMB (`139`, `445`)**:
  ```bash
  smbclient -L //10.10.10.10/ -N         # List shares anonymously
  smbmap -H 10.10.10.10                  # Check read/write permissions
  enum4linux-ng -A 10.10.10.10           # Full SMB/RPC/user enumeration
  ```
- **FTP (`21`)**:
  - Test `anonymous` login (`ftp 10.10.10.10`, user `anonymous`, blank password).
- **SNMP (`161/UDP`)**:
  ```bash
  snmpwalk -v2c -c public 10.10.10.10
  ```
- **DNS (`53`)**:
  - Attempt zone transfer: `dig axfr @10.10.10.10 example.com`
