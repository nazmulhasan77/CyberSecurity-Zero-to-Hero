# Active Reconnaissance & Scanning

Active recon interacts directly with the target to discover live hosts, open ports, and running services.

## Nmap Workflow
```bash
# 1. Host discovery
nmap -sn 10.10.10.0/24

# 2. Fast top-1000 TCP scan
nmap -sS -T4 -oN initial.txt <target>

# 3. Full port scan + service/OS detection + default scripts
nmap -p- -sC -sV -O -oA full_scan <target>

# 4. UDP top ports
nmap -sU --top-ports 20 <target>
```

## Service Enumeration Next Steps
- **HTTP/HTTPS (80/443)**: Inspect headers, `robots.txt`, directory brute-forcing (`ffuf`, `gobuster`).
- **SMB (445)**: `smbclient -L //<target>/ -N`, `enum4linux-ng`.
- **FTP (21)**: Check for anonymous login.
- **SSH (22)**: Check banner/version, auth methods.
