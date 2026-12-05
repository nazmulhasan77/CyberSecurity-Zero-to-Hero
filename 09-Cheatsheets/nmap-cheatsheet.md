# Nmap Cheatsheet

```bash
nmap -sn 10.10.10.0/24                  # Ping sweep (host discovery)
nmap -sS -T4 -p- <target>               # All TCP ports SYN scan
nmap -sV -sC -p 22,80,443 <target>      # Version + default NSE scripts
nmap -O <target>                        # OS detection
nmap -sU --top-ports 20 <target>        # Top 20 UDP ports
nmap --script vuln <target>             # Run vulnerability scripts
```
