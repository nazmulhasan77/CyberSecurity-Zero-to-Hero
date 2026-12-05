# Passive Reconnaissance & OSINT (Open-Source Intelligence)

Passive reconnaissance is the art of collecting intelligence about a target organization, domain, or infrastructure **without sending any direct traffic** to the target's servers. Because no packets touch the target, passive recon leaves zero logs on target systems.

---

## 1. Domain, WHOIS & ASN Intelligence
Understanding who owns an IP block or domain helps map the external attack surface.
- **WHOIS Lookup**: Reveals registrar, registration/expiration dates, nameservers, and sometimes registrant contacts.
  ```bash
  whois example.com
  whois 93.184.216.34
  ```
- **ASN (Autonomous System Number) & BGP**: Maps all IP ranges owned by an organization (`bgp.he.net`, `asnlookup`).

---

## 2. DNS & Subdomain Enumeration (Passive)
- **Certificate Transparency (CT) Logs**: Every public SSL/TLS certificate is logged in CT logs, exposing internal or forgotten subdomains (`dev.`, `staging.`, `vpn.`).
  ```bash
  curl -s "https://crt.sh/?q=%25.example.com&output=json" | jq -r '.[].name_value' | sort -u
  ```
- **Passive DNS & Subdomain Tools**:
  ```bash
  subfinder -d example.com -silent
  amass enum -passive -d example.com
  dig example.com ANY +noall +answer
  dig example.com TXT   # Reveals SPF, DKIM, domain verification tokens
  ```

---

## 3. Google Dorking (Search Engine Hacking)
Search operators uncover exposed admin panels, sensitive documents, and misconfigured directories indexed by search engines:
- `site:example.com filetype:pdf` — Find public PDFs (often contain author metadata, internal emails).
- `site:example.com inurl:admin OR inurl:login` — Locate login portals.
- `site:example.com intitle:"index of"` — Discover open directory listings.
- `site:example.com ext:env OR ext:sql OR ext:log` — Hunt for leaked config/database files.
- `site:github.com "example.com" password OR api_key` — Find accidental credential leaks in public code.

---

## 4. Internet-Wide Scanners (Shodan, Censys, FOFA)
Instead of scanning the target yourself, query pre-indexed internet scan databases:
- **Shodan** (`shodan.io`):
  - `org:"Target Corp"` — All exposed hosts belonging to an organization.
  - `ssl:"example.com"` — Hosts presenting a matching TLS certificate.
  - `http.title:"Dashboard"` — Exposed admin dashboards.
- **Wayback Machine** (`web.archive.org` / `gau` / `waybackurls`):
  - Recover deleted endpoints, old API versions, and legacy JavaScript files containing hardcoded endpoints.

---

## 5. Metadata & Document Analysis
Public `.pdf`, `.docx`, and `.jpg` files often leak usernames, internal paths, and software versions:
```bash
exiftool document.pdf
```
