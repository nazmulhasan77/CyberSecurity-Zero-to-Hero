# Burp Suite

- **Official Link**: https://portswigger.net/burp
- **Category**: Web Application Security Testing Proxy
- **Install**: https://portswigger.net/burp/communitydownload (Community Edition is free)

## Core Modules & Workflow
1. **Proxy**: Intercepts HTTP/HTTPS traffic between browser and server (default `127.0.0.1:8080`). Install Burp's CA certificate (`http://burpsuite`) in your browser to inspect HTTPS.
2. **Target (Site Map)**: Automatically maps discovered endpoints, parameters, and responses.
3. **Repeater (`Ctrl+R`)**: Manually modify and resend individual HTTP requests to test for SQLi, XSS, IDOR, SSRF, and auth bypasses.
4. **Intruder (`Ctrl+I`)**: Automated fuzzing and brute-forcing of parameters, headers, or credentials.
5. **Decoder**: Encode/decode Base64, URL, Hex, HTML, and Gzip.
6. **Comparer**: Diff two responses (e.g., valid vs invalid login).
