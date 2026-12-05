# Ffuf (Fuzz Faster U Fool)

- **Official Link**: https://github.com/ffuf/ffuf
- **Category**: High-Speed Web Fuzzer
- **Install**: `sudo apt install ffuf` or `go install github.com/ffuf/ffuf/v2@latest`

## Key Flags
- `-u`: Target URL with `FUZZ` keyword
- `-w`: Wordlist path
- `-mc`: Match HTTP status codes (e.g. `200,301,302`)
- `-fc`: Filter out status codes (e.g. `404`)
- `-fs`: Filter by response size
- `-H`: Custom HTTP header

## Practical Examples
```bash
# 1. Directory fuzzing
ffuf -u http://10.10.10.10/FUZZ -w /usr/share/wordlists/dirb/common.txt -mc 200,301,302,403

# 2. VHost / Subdomain fuzzing (filtering out default size)
ffuf -u http://example.com -H "Host: FUZZ.example.com" -w subdomains.txt -fs 1234

# 3. GET parameter fuzzing
ffuf -u "http://example.com/page.php?FUZZ=test" -w params.txt -fs 512

# 4. Extension fuzzing
ffuf -u http://example.com/indexFUZZ -w extensions.txt -mc 200
```
