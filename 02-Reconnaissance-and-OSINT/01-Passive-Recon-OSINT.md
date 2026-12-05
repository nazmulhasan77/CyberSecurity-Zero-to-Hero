# Passive Reconnaissance & OSINT

Passive recon gathers information from publicly available sources without sending traffic directly to the target.

## Techniques
- **WHOIS & ASN Lookup**: Identify domain registrar, IP ranges, and organization ownership.
- **DNS Enumeration**: `dig`, `nslookup`, `dnsrecon`, Certificate Transparency logs (`crt.sh`).
- **Google Dorking**:
  - `site:example.com filetype:pdf`
  - `site:example.com inurl:admin`
  - `site:example.com intitle:"index of"`
- **Shodan / Censys**: Search for internet-facing services, open ports, and banners.
- **GitHub / Code Leaks**: Search for accidentally committed API keys, `.env` files, or internal URLs.
