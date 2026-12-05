# Burp Suite & Web Testing Cheatsheet

- **Proxy**: `127.0.0.1:8080`
- **Directory Fuzzing**: `ffuf -u http://target/FUZZ -w wordlist.txt -mc 200,301,302,403`
- **Subdomain Fuzzing**: `ffuf -u http://target -H "Host: FUZZ.target" -w subdomains.txt -fs <size>`
- **SQLi Quick Check**: `'`, `"`, `' OR 1=1--`, `' UNION SELECT NULL--`
- **XSS Quick Check**: `<script>alert(1)</script>`, `<img src=x onerror=alert(1)>`
