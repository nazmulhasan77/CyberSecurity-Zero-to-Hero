# TLS, PKI & Certificates

## TLS 1.3 Handshake (Simplified)
1. **ClientHello**: Supported cipher suites + key share.
2. **ServerHello**: Chosen cipher + server key share + Certificate + CertificateVerify.
3. **Finished**: Both sides derive session keys and switch to encrypted communication.

## Public Key Infrastructure (PKI)
- **Certificate Authority (CA)**: Trusted third party that signs X.509 certificates.
- **Chain of Trust**: Root CA → Intermediate CA → Leaf (Server) Certificate.

## SSH Keys
```bash
ssh-keygen -t ed25519 -C "user@example.com"
ssh-copy-id user@target
```
