# Symmetric, Asymmetric Encryption & Hashing

Cryptography protects data confidentiality, integrity, and authenticity. Understanding the difference between **encoding**, **hashing**, and **encryption** is critical.

---

## 1. Encoding vs Hashing vs Encryption
| Mechanism | Reversible? | Key Required? | Purpose |
|-----------|-------------|---------------|---------|
| **Encoding** (Base64, Hex, URL) | Yes (anyone) | No | Data transport / formatting (NOT security) |
| **Hashing** (SHA-256, Argon2) | No (one-way) | No (unless HMAC) | Integrity verification & password storage |
| **Encryption** (AES, RSA) | Yes (with key) | Yes | Confidentiality |

---

## 2. Symmetric Encryption (Shared Secret Key)
Both sender and receiver use the **same secret key**. Extremely fast for encrypting large volumes of data.
- **Recommended Algorithms**:
  - **AES-GCM** (Authenticated Encryption — provides both confidentiality and integrity).
  - **ChaCha20-Poly1305** (Modern, fast on devices without AES hardware acceleration).
- **Avoid / Deprecated**: DES, 3DES, RC4, and **AES-ECB** (ECB mode leaks patterns in plaintext!).

---

## 3. Asymmetric Encryption (Public / Private Key Pair)
Uses a mathematically linked key pair: **Public Key** (encrypts data / verifies signatures) and **Private Key** (decrypts data / creates signatures).
- **Algorithms**:
  - **RSA** (2048-bit minimum, 4096-bit for long-term keys)
  - **ECC (Elliptic Curve Cryptography)** — e.g., **Ed25519** (signatures), **X25519** (key exchange). Much smaller keys with equivalent security to RSA.
- **Hybrid Encryption**: In practice (like TLS), asymmetric crypto securely exchanges a symmetric session key, and symmetric crypto encrypts the actual traffic.

---

## 4. Hashing, HMAC & Password Storage
- **Integrity Hashing**: `SHA-256`, `SHA-384`, `SHA-512`, `BLAKE2`. Avoid `MD5` and `SHA-1` (collision attacks exist).
- **HMAC (Hash-based Message Authentication Code)**: `HMAC(key, message)` verifies both integrity and authenticity.
- **Password Storage**: Never store plaintext or raw `SHA-256(password)`. Always use a **unique random salt** per user + a slow, memory-hard KDF:
  - **Argon2id** (best / OWASP #1 choice)
  - **bcrypt** or **scrypt**
