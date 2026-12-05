# Networking Basics

## OSI Model vs TCP/IP Model
| Layer | OSI | TCP/IP | Examples |
|-------|-----|--------|----------|
| 7 | Application | Application | HTTP, HTTPS, DNS, SSH, FTP, SMTP |
| 6 | Presentation | Application | TLS/SSL, JPEG, UTF-8 |
| 5 | Session | Application | NetBIOS, RPC |
| 4 | Transport | Transport | TCP (reliable), UDP (fast/connectionless) |
| 3 | Network | Internet | IP (IPv4/IPv6), ICMP, Routing |
| 2 | Data Link | Network Access | Ethernet, MAC Address, ARP, Switches |
| 1 | Physical | Network Access | Cables, Wi-Fi radio, Hubs |

## Essential Ports & Protocols
- `21` — FTP (File Transfer)
- `22` — SSH (Secure Shell)
- `23` — Telnet (Unencrypted remote shell)
- `25` — SMTP (Email routing)
- `53` — DNS (Domain Name System, TCP/UDP)
- `80` / `443` — HTTP / HTTPS
- `139` / `445` — SMB (Windows File Sharing)
- `3389` — RDP (Remote Desktop Protocol)

## TCP 3-Way Handshake
1. **SYN** (Client → Server)
2. **SYN-ACK** (Server → Client)
3. **ACK** (Client → Server)

## Quick Troubleshooting Commands
```bash
ping -c 4 8.8.8.8          # Test reachability (ICMP)
traceroute example.com     # Trace network path
dig example.com ANY        # DNS lookup
ip a / ifconfig            # View network interfaces
ss -tulnp                  # View listening ports & processes
```
