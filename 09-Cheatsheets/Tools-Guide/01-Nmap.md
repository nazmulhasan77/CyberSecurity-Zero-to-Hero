# Nmap (Network Mapper) — Complete Guide

- **Official Link**: https://nmap.org/
- **Documentation / NSE Scripts**: https://nmap.org/nsedoc/
- **Category**: Host Discovery, Port Scanning, Service & OS Fingerprinting
- **Install**: `sudo apt install nmap` (Linux) / `winget install Insecure.Nmap` (Windows)

---

## Scan Types & Core Flags
| Flag | Meaning | Notes |
|------|---------|-------|
| `-sn` | Ping Sweep | Host discovery only (no port scan) |
| `-Pn` | Skip Ping | Treat all hosts as online (use when ICMP is blocked) |
| `-sS` | TCP SYN (Stealth) Scan | Fast half-open scan (requires root/admin) |
| `-sT` | TCP Connect Scan | Full 3-way handshake (works without root) |
| `-sU` | UDP Scan | Slow; combine with `--top-ports 20` or `100` |
| `-sV` | Service Version | Probes open ports to identify software & version |
| `-sC` | Default Scripts | Equivalent to `--script=default` |
| `-O` | OS Detection | Fingerprints target OS via TCP/IP stack |
| `-A` | Aggressive | Enables `-O -sV -sC --traceroute` |
| `-p-` | All Ports | Scans ports `1–65535` (default is top 1000) |
| `-T0`..`-T5` | Timing Templates | `T4` is standard for fast, reliable scans |
| `-oA <name>` | Output All | Saves `.nmap`, `.xml`, and `.gnmap` files |

---

## Real-World Usage Examples
```bash
# 1. Discover live hosts on a subnet
nmap -sn 10.10.10.0/24

# 2. Fast full TCP port discovery
nmap -p- --min-rate 2000 -T4 -Pn -oN ports.txt 10.10.10.10

# 3. Deep enumeration on discovered open ports
nmap -p 22,80,445,3306 -sC -sV -O -oA detailed 10.10.10.10

# 4. Scan top 20 UDP ports
sudo nmap -sU --top-ports 20 -sV 10.10.10.10

# 5. Run targeted NSE scripts (SMB, HTTP, Vulnerabilities)
nmap -p 445 --script smb-enum-shares,smb-os-discovery,smb-vuln-ms17-010 10.10.10.10
nmap -p 80 --script http-enum,http-title 10.10.10.10
```
