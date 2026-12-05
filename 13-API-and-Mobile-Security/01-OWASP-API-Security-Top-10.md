# OWASP API Security Top 10

Modern applications expose REST and GraphQL APIs directly to mobile apps and SPAs, making API-specific logic flaws a primary target.

---

## 1. Critical API Vulnerabilities
1. **API1: Broken Object Level Authorization (BOLA / IDOR)**
   - Changing `GET /api/v1/orders/1001` to `1002` returns another user's order because the backend checks authentication (valid JWT) but fails to check ownership (`order.user_id == current_user.id`).
2. **API2: Broken Authentication**
   - Missing brute-force rate limits on `/api/login` or `/api/otp`, weak JWT signing secrets, `alg: none` acceptance, or tokens that never expire on logout.
3. **API3: Broken Object Property Level Authorization (Mass Assignment & Excessive Data Exposure)**
   - *Mass Assignment*: Attacker sends `{"email":"a@b.com","is_admin":true}` during signup/profile update and the ORM binds `is_admin` directly.
   - *Excessive Data Exposure*: API returns the entire user database row (including `password_hash`, `ssn`) and relies on the frontend to hide fields.
4. **API4: Unrestricted Resource Consumption**
   - No rate limiting, missing max page size (`?limit=1000000`), or expensive GraphQL nested queries causing DoS.
5. **API5: Broken Function Level Authorization (BFLA)**
   - Standard user calls `DELETE /api/v1/admin/users/5` and succeeds because admin role checks are missing on the endpoint.
6. **API7: Server-Side Request Forgery (SSRF)** & **API8: Security Misconfiguration**
   - Unvalidated webhook/avatar URLs, overly permissive CORS, verbose stack traces, or exposed `/swagger-ui.html` / `/openapi.json` in production.
7. **API9: Improper Inventory Management**
   - Forgotten legacy API versions (`/api/v1/login` still active without MFA while `/api/v2/login` is patched).
