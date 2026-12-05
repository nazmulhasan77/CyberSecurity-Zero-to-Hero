# cURL — Complete Guide

- **Official Link**: https://curl.se/
- **Category**: Command-Line HTTP/HTTPS & API Client
- **Install**: Pre-installed on Linux, macOS, and Windows 10/11

---

## Essential Flags
| Flag | Purpose |
|------|---------|
| `-I` | Send `HEAD` request and show response headers only |
| `-i` | Include HTTP response headers above the body |
| `-X <METHOD>` | Custom HTTP method (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`) |
| `-H "<Header>"` | Add custom request header (repeatable) |
| `-d "<data>"` | Send POST/PUT request body |
| `-b` / `-c` | Send cookies (`-b "session=abc"`) / Save cookies (`-c cookies.txt`) |
| `-L` | Follow HTTP `301`/`302` redirects |
| `-k` | Ignore self-signed/invalid TLS certificates |
| `-v` | Verbose output (DNS, TLS handshake, full request & response headers) |
| `-x <proxy>` | Route through proxy (e.g., `-x http://127.0.0.1:8080` for Burp Suite) |
| `-o <file>` / `-O` | Save response to named file or remote filename |

---

## Real-World Usage Examples
```bash
# 1. Inspect headers & follow redirects
curl -IL https://example.com

# 2. Test REST API with JSON body & Bearer JWT
curl -X POST https://api.example.com/v1/users \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <TOKEN>" \
  -d '{"username":"alice","role":"user"}'

# 3. Route cURL request through Burp Suite for inspection
curl -k -x http://127.0.0.1:8080 https://target.local/api/health

# 4. Download & inspect a script safely before running
curl -sSL http://10.10.10.10/linpeas.sh -o linpeas.sh
```
