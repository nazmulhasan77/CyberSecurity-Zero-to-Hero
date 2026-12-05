# Web Testing Methodology

## 1. Mapping & Discovery
- Proxy all browser traffic through **Burp Suite**.
- Inspect `robots.txt`, `sitemap.xml`, JavaScript files, and API endpoints.
- Directory & file fuzzing:
  ```bash
  ffuf -u http://target/FUZZ -w /usr/share/wordlists/dirb/common.txt -mc 200,301,302,403
  ```

## 2. Input & Auth Testing
- Test every parameter (GET, POST, JSON, Headers, Cookies) for Injection, XSS, and IDOR.
- Check JWT tokens (algorithm `none`, weak secrets, missing signature verification).
- Test file upload endpoints (extension bypass, MIME type spoofing, path traversal).
