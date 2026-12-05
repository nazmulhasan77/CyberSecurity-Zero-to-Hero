# cURL

- **Official Link**: https://curl.se/
- **Category**: Command-Line HTTP/API Client
- **Install**: Pre-installed on Linux, macOS, and Windows 10/11.

## Key Flags
- `-I`: Fetch HTTP headers only
- `-i`: Include response headers in output
- `-X <METHOD>`: Specify HTTP method (`GET`, `POST`, `PUT`, `DELETE`)
- `-H "<Header>"`: Add custom header
- `-d "<data>"`: Send POST body data
- `-L`: Follow redirects
- `-k`: Ignore SSL/TLS certificate warnings
- `-v`: Verbose (shows TLS handshake, request & response headers)

## Practical Examples
```bash
# 1. Inspect headers & follow redirects
curl -IL http://example.com

# 2. Send JSON POST request with Bearer token
curl -X POST https://api.example.com/login \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <TOKEN>" \
  -d '{"user":"admin","pass":"secret"}'

# 3. Download a file
curl -O http://10.10.10.10/linpeas.sh
```
