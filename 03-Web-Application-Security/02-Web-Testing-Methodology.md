# Web Application Testing Methodology

A structured, repeatable workflow for testing web applications and APIs (aligned with the OWASP Web Security Testing Guide).

---

## Phase 1: Reconnaissance & Mapping
1. Configure your browser to route traffic through **Burp Suite** (`127.0.0.1:8080`).
2. Browse the entire application manually (both unauthenticated and authenticated) to populate Burp's **Site Map**.
3. Inspect:
   - `robots.txt`, `sitemap.xml`, `.well-known/security.txt`
   - Client-side `.js` bundles (often reveal hidden `/api/admin/*` routes and parameters)
   - HTTP response headers (`Server`, `X-Powered-By`, `CSP`, `CORS`)
4. Content Discovery:
   ```bash
   ffuf -u https://target.com/FUZZ -w /usr/share/seclists/Discovery/Web-Content/raft-medium-directories.txt -mc 200,301,302,403
   ```

---

## Phase 2: Authentication & Session Management
- Test password policy, account lockout / rate limiting, and username enumeration on login & forgot-password flows.
- Inspect cookies: verify `Secure`, `HttpOnly`, and `SameSite` attributes.
- If **JWT** is used:
  - Decode header & payload (`jwt.io` or Burp JWT Editor).
  - Test for `alg: none`, weak HMAC secrets (`hashcat -m 16500`), or `kid` path traversal.

---

## Phase 3: Authorization & Business Logic
- Create **two accounts** (User A & User B, or Admin & Standard User).
- Replay User B's privileged requests using User A's session cookie/JWT (check for **IDOR** and **Broken Function Level Authorization**).
- Test business logic flaws: negative quantities, price manipulation, skipping multi-step checkout/verification steps.

---

## Phase 4: Input Validation & Server-Side Checks
- Fuzz every parameter (query, JSON body, headers, cookies) in **Burp Repeater**:
  - SQLi (`'`, `"`, `1' AND SLEEP(5)--`)
  - XSS (`"><svg onload=alert(1)>`)
  - SSTI (`{{7*7}}`, `${7*7}`)
  - Path Traversal / LFI (`../../../../etc/passwd`)
  - File Upload bypasses (double extensions `.php.jpg`, MIME spoofing, SVG XSS).
