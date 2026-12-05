# Burp Suite — Complete Guide

- **Official Link**: https://portswigger.net/burp
- **Free Training Labs**: https://portswigger.net/web-security
- **Category**: Web Application Intercepting Proxy & Security Scanner
- **Install**: Pre-installed on Kali Linux (`burpsuite`) or download Community Edition from PortSwigger.

---

## 1. Initial Setup (Browser + HTTPS Interception)
1. Start Burp → **Proxy → Proxy settings** → verify listener on `127.0.0.1:8080`.
2. Configure Firefox (or FoxyProxy extension) to proxy HTTP/HTTPS through `127.0.0.1:8080`.
3. Visit `http://burpsuite` in the proxied browser, download **CA Certificate**, and import it into Firefox (*Settings → Privacy & Security → Certificates → View Certificates → Authorities → Import* → trust for websites).

---

## 2. Essential Tabs & Shortcuts
- **Proxy → Intercept (`Ctrl+T` / Toggle)**: Pause live requests before they reach the server to tamper parameters, headers, or cookies.
- **Proxy → HTTP History**: Full searchable log of every request/response.
- **Target → Site Map & Scope**: Right-click target domain → *Add to scope* (and filter HTTP History to *Show only in-scope items*).
- **Repeater (`Ctrl+R`)**: Send any request to Repeater to manually tweak parameters/headers and compare responses (`SQLi`, `IDOR`, `SSRF`, `XSS`, `JWT`).
- **Intruder (`Ctrl+I`)**: Automated payload insertion (Sniper, Battering Ram, Pitchfork, Cluster Bomb) for fuzzing IDs, pins, or parameters.
- **Decoder**: Instantly Base64/URL/Hex/HTML encode or decode strings.
- **Comparer**: Highlight exact byte/word differences between two HTTP responses (great for Blind SQLi or Auth checks).
