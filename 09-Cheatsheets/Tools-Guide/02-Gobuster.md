# Gobuster — Complete Guide

- **Official Link**: https://github.com/OJ/gobuster
- **Category**: URI Directory/File, DNS Subdomain & Virtual Host Brute-Forcer
- **Install**: `sudo apt install gobuster` or `go install github.com/OJ/gobuster/v3@latest`

---

## Core Modes
- `dir`: Brute-force directories and files on a web server.
- `dns`: Brute-force subdomains via DNS queries.
- `vhost`: Brute-force virtual hosts by modifying the HTTP `Host:` header.
- `fuzz`: Fuzz arbitrary URL/header positions (`FUZZ`).

---

## Essential Flags
- `-u <url>`: Target URL
- `-w <wordlist>`: Wordlist path (e.g., SecLists)
- `-t <threads>`: Number of concurrent threads (default `10`, often `40–50`)
- `-x <exts>`: File extensions to append (e.g., `-x php,html,txt,bak`)
- `-s <codes>`: Positive status codes to match
- `-b <codes>`: Status codes to blacklist (e.g., `-b 404,403`)
- `-k`: Skip TLS certificate verification
- `-o <file>`: Save output to file

---

## Real-World Usage Examples
```bash
# 1. Basic directory scan
gobuster dir -u http://10.10.10.10 -w /usr/share/wordlists/dirb/common.txt -t 50

# 2. Scan with file extensions & ignore self-signed SSL warning
gobuster dir -u https://10.10.10.10 -w /usr/share/seclists/Discovery/Web-Content/raft-medium-directories.txt -x php,txt,bak,zip -k -t 50 -o gobuster.out

# 3. Subdomain DNS brute-force
gobuster dns -d example.com -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt -t 50

# 4. Virtual Host (VHost) discovery (often finds internal dev/admin sites on same IP)
gobuster vhost -u http://example.com -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt --append-domain
```
