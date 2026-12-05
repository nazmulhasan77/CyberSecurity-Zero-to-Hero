# OWASP Top 10 & Critical Web Vulnerabilities

The **OWASP Top 10** is the industry-standard awareness document for the most critical security risks to web applications.

---

## 1. Broken Access Control (IDOR, Privilege Escalation)
- **What it is**: Users can act outside their intended permissions — reading/modifying other users' records or accessing admin endpoints.
- **Example (IDOR)**: Changing `GET /api/invoice?id=1001` to `id=1002` returns another customer's invoice.
- **Prevention**:
  - Enforce server-side authorization (`user.id == resource.owner_id`) on **every** endpoint.
  - Deny by default; never rely solely on client-side hidden UI elements or predictable sequential IDs.

---

## 2. Cryptographic Failures
- **What it is**: Exposing sensitive data via weak encryption, plaintext HTTP, or poor password hashing.
- **Prevention**:
  - Enforce HTTPS (TLS 1.2/1.3) with HSTS.
  - Hash passwords with **Argon2id** or **bcrypt** (never MD5/SHA1/unsalted SHA256).
  - Encrypt sensitive data at rest with **AES-256-GCM**.

---

## 3. Injection (SQLi, Command Injection, SSTI)
- **SQL Injection**: Untrusted input alters database query logic.
  - Vulnerable: `"SELECT * FROM users WHERE name = '" + user + "'"`
  - Payload: `' OR 1=1--` or `' UNION SELECT username,password FROM users--`
  - **Fix**: Always use **parameterized queries / prepared statements**.
- **Command Injection**: Passing user input directly to OS shells (`os.system("ping " + ip)` → `8.8.8.8; id`).
  - **Fix**: Avoid shell invocation; pass argument arrays (`subprocess.run(["ping", "-c", "1", ip])`) and strictly validate input.

---

## 4. Cross-Site Scripting (XSS)
- **Types**:
  - **Reflected XSS**: Payload in URL/query is echoed immediately in response.
  - **Stored XSS**: Payload is saved in DB (e.g., comment/profile) and executes for every visitor.
  - **DOM-based XSS**: Client-side JavaScript writes untrusted `location.hash` / `innerHTML` unsafely.
- **Prevention**:
  - Context-aware output encoding, use `textContent` instead of `innerHTML`, enforce strict **Content Security Policy (CSP)**, and mark session cookies `HttpOnly`.

---

## 5. Server-Side Request Forgery (SSRF)
- **What it is**: Tricking the server into making HTTP requests to internal services (`http://127.0.0.1:8080/admin` or cloud metadata `http://169.254.169.254/latest/meta-data/`).
- **Prevention**: Allowlist permitted domains/schemes, block private/loopback/link-local IP ranges after DNS resolution, and enforce IMDSv2 on AWS.

---

## 6. Cross-Site Request Forgery (CSRF)
- **What it is**: Forcing an authenticated user's browser to submit unintended state-changing requests (e.g., password change, funds transfer).
- **Prevention**: Anti-CSRF tokens (`Synchronizer Token Pattern`), `SameSite=Lax` or `Strict` cookies, and re-authentication for sensitive actions.
