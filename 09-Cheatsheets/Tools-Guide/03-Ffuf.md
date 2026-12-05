# Ffuf (Fuzz Faster U Fool) — Complete Guide

- **Official Link**: https://github.com/ffuf/ffuf
- **Category**: High-Speed Web Fuzzer (Go)
- **Install**: `sudo apt install ffuf` or `go install github.com/ffuf/ffuf/v2@latest`

---

## Why Ffuf?
Ffuf is extremely fast and flexible — anywhere you place the keyword `FUZZ` (URL path, query parameter, `Host:` header, POST body, cookie), Ffuf substitutes wordlist entries.

---

## Key Flags (Matching vs Filtering)
- `-u <url>`: Target URL containing `FUZZ`
- `-w <file>`: Wordlist (can add `:ALIAS`, e.g., `-w users.txt:USER -w pass.txt:PASS`)
- `-mc <codes>`: **Match** HTTP status codes (e.g. `-mc 200,301,302,403`)
- `-fc <codes>`: **Filter** (hide) HTTP status codes
- `-fs <size>`: **Filter** by response byte size (essential for VHost & wildcard 200 responses!)
- `-fw <words>` / `-fl <lines>`: Filter by word count / line count
- `-H "<Header>"`: Custom header (`-H "Host: FUZZ.target.com"`)
- `-X <METHOD>` / `-d "<data>"`: HTTP method and POST body
- `-recursion`: Automatically recurse into discovered directories

---

## Real-World Usage Examples
```bash
# 1. Directory fuzzing
ffuf -u http://10.10.10.10/FUZZ -w /usr/share/seclists/Discovery/Web-Content/common.txt -mc 200,204,301,302,307,401,403

# 2. VHost fuzzing (filter out default response size)
ffuf -u http://target.htb -H "Host: FUZZ.target.htb" -w /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt -fs 154

# 3. GET parameter discovery
ffuf -u "http://target.htb/page.php?FUZZ=test" -w /usr/share/seclists/Discovery/Web-Content/burp-parameter-names.txt -fs 892

# 4. POST JSON fuzzing
ffuf -u http://target.htb/api/login -X POST -H "Content-Type: application/json" -d '{"user":"admin","pass":"FUZZ"}' -w rockyou.txt -fc 401
```
