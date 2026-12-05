# Nmap (Network Mapper)

- **Official Link**: https://nmap.org/
- **Category**: Network Discovery & Port Scanning
- **Install**: `sudo apt install nmap` (Linux) / `winget install Insecure.Nmap` (Windows)

## Key Flags
- `-sn`: Ping sweep (no port scan)
- `-sS`: TCP SYN stealth scan (default with root)
- `-sT`: TCP Connect scan (non-root)
- `-sU`: UDP scan
- `-sV`: Service & version detection
- `-sC`: Run default NSE scripts
- `-O`: OS detection
- `-p-`: Scan all 65,535 ports
- `-T4`: Aggressive timing (faster)
- `-oA <name>`: Save output in `.nmap`, `.xml`, and `.gnmap`

## Practical Examples
```bash
# 1. Discover live hosts on a subnet
nmap -sn 192.168.1.0/24

# 2. Fast initial TCP scan
nmap -sS -T4 -oN initial.txt 10.10.10.10

# 3. Deep scan on open ports
nmap -p 22,80,443 -sC -sV -O -oA deep_scan 10.10.10.10

# 4. Vulnerability & SMB enumeration scripts
nmap --script vuln 10.10.10.10
nmap -p 445 --script smb-enum-shares,smb-enum-users 10.10.10.10
```
