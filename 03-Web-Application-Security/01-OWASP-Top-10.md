# OWASP Top 10 & Common Web Vulnerabilities

## Key Vulnerabilities
1. **Broken Access Control (IDOR / Privilege Escalation)**:
   - Accessing another user's data by changing `/api/user/101` to `/api/user/102`.
   - **Fix**: Enforce server-side authorization checks on every request.
2. **Injection (SQLi, Command Injection, SSTI)**:
   - Untrusted input interpreted as code/query (`' OR 1=1--`).
   - **Fix**: Parameterized queries (prepared statements), strict input validation.
3. **Cross-Site Scripting (XSS)**:
   - Reflected, Stored, or DOM-based JavaScript execution in a victim's browser.
   - **Fix**: Context-aware output encoding, Content Security Policy (CSP), `HttpOnly` cookies.
4. **Server-Side Request Forgery (SSRF)**:
   - Forcing the server to make requests to internal services (`http://169.254.169.254/latest/meta-data/`).
   - **Fix**: Allowlist permitted domains/IPs, block private/metadata IP ranges.
5. **Authentication & Session Failures**:
   - Weak passwords, missing rate limiting, predictable session tokens.
   - **Fix**: MFA, strong hashing (Argon2/bcrypt), secure session flags (`Secure`, `HttpOnly`, `SameSite`).
