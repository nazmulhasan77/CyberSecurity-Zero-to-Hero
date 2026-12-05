# Gobuster

- **Official Link**: https://github.com/OJ/gobuster
- **Category**: Directory, DNS & VHost Brute-Forcing
- **Install**: `sudo apt install gobuster` or `go install github.com/OJ/gobuster/v3@latest`

## Modes
- `dir`: Directory & file brute-forcing
- `dns`: Subdomain brute-forcing
- `vhost`: Virtual host discovery

## Practical Examples
```bash
# 1. Directory brute-forcing
gobuster dir -u http://10.10.10.10 -w /usr/share/wordlists/dirb/common.txt -t 50

# 2. Search for specific file extensions
gobuster dir -u http://10.10.10.10 -w /usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt -x php,txt,html,bak

# 3. Subdomain enumeration
gobuster dns -d example.com -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt

# 4. Virtual Host (VHost) enumeration
gobuster vhost -u http://example.com -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt --append-domain
```
