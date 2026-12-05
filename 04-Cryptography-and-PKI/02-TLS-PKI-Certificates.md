# TLS, PKI & Certificates

## 1. Public Key Infrastructure (PKI)
PKI binds public keys to verified identities (domains, organizations, users) using **X.509 digital certificates**.
- **Certificate Authority (CA)**: Trusted entity (e.g., Let's Encrypt, DigiCert) that cryptographically signs certificates.
- **Chain of Trust**:
  1. **Root CA** (pre-installed in your OS/browser trust store)
  2. **Intermediate CA** (signed by Root CA)
  3. **Leaf / Server Certificate** (signed by Intermediate CA for `example.com`)

---

## 2. TLS 1.3 Handshake (How HTTPS Secures Traffic)
TLS 1.3 completes encryption negotiation in **1-RTT** (one round trip):
1. **ClientHello**: Client sends supported TLS versions, cipher suites, and an ephemeral Diffie-Hellman (`ECDHE`) key share.
2. **ServerHello + Certificate + Finished**: Server selects cipher, sends its ephemeral key share, X.509 certificate, and `CertificateVerify` signature.
3. **Client Finished**: Client verifies the server's certificate against its Root CA store and derives identical session keys (**Perfect Forward Secrecy** — compromising the server's long-term private key later cannot decrypt past traffic).

---

## 3. Inspecting TLS & Managing SSH/GPG Keys
```bash
# Inspect a live server's TLS certificate & chain
openssl s_client -connect example.com:443 -servername example.com

# Generate a self-signed cert for local lab testing
openssl req -x509 -newkey rsa:4096 -keyout key.pem -out cert.pem -days 365 -nodes

# Generate modern Ed25519 SSH key pair
ssh-keygen -t ed25519 -C "user@lab"
```
