# Symmetric, Asymmetric Encryption & Hashing

## Symmetric Encryption (Same Key)
- **Algorithms**: AES-GCM (recommended), ChaCha20-Poly1305. Avoid DES, 3DES, RC4, and AES-ECB.
- **Use case**: Fast bulk data encryption.

## Asymmetric Encryption (Public / Private Key)
- **Algorithms**: RSA (2048/4096-bit), ECC (Ed25519, Curve25519).
- **Use case**: Key exchange, digital signatures, identity verification.

## Hashing & Password Storage
- **General Integrity**: SHA-256, SHA-3. (Avoid MD5 and SHA-1 for security).
- **MAC / HMAC**: Hash + secret key to verify both integrity and authenticity.
- **Password Hashing**: Always use slow, salted, memory-hard functions: **Argon2id**, **bcrypt**, or **scrypt**.
