# OWASP API Security Top 10

## Key API Vulnerabilities
1. **API1: Broken Object Level Authorization (BOLA / IDOR)**:
   - Accessing `/api/orders/9001` with another user's token.
   - **Fix**: Verify object ownership on every request.
2. **API2: Broken Authentication**:
   - Weak JWT secrets, missing token expiration, `alg: none` bypass, no brute-force protection.
3. **API3: Broken Object Property Level Authorization (Mass Assignment)**:
   - Sending `{"role": "admin"}` in a profile update request and having the backend bind it directly.
   - **Fix**: Explicitly allowlist updatable fields.
4. **API4: Unrestricted Resource Consumption**:
   - Missing rate limiting, oversized payloads, or unbounded pagination (`?limit=999999`).
5. **API7: Server-Side Request Forgery (SSRF)** & **API8: Security Misconfiguration**:
   - Permissive CORS (`Access-Control-Allow-Origin: *` with credentials), verbose stack traces, exposed Swagger/OpenAPI docs in production.
