# Hashcat — Complete Guide

- **Official Link**: https://hashcat.net/hashcat/
- **Example Hashes Wiki**: https://hashcat.net/wiki/doku.php?id=example_hashes
- **Category**: GPU-Accelerated Password Recovery
- **Install**: `sudo apt install hashcat`

---

## Attack Modes (`-a`)
- `-a 0`: **Straight / Dictionary** (wordlist + optional `-r` rules)
- `-a 1`: **Combinator** (concatenates two wordlists)
- `-a 3`: **Brute-Force / Mask** (`?l` lower, `?u` upper, `?d` digit, `?s` special, `?a` all)
- `-a 6` / `-a 7`: **Hybrid** (Wordlist + Mask or Mask + Wordlist)

---

## Essential Hash Modes (`-m`)
| Mode | Hash Type | Example Prefix / Length |
|------|-----------|-------------------------|
| `0` | MD5 | 32 hex chars |
| `100` | SHA-1 | 40 hex chars |
| `1000` | NTLM | Windows SAM/NTDS hash |
| `1400` | SHA-256 | 64 hex chars |
| `1800` | sha512crypt | `$6$...` (Linux `/etc/shadow`) |
| `3200` | bcrypt | `$2a$`, `$2b$`, `$2y$` |
| `5600` | NetNTLMv2 | Captured via Responder |
| `13100` | Kerberoast (TGS) | `$krb5tgs$23$...` |
| `18200` | AS-REP Roast | `$krb5asrep$23$...` |
| `22000` | WPA-PBKDF2-PMKID+EAPOL | Wi-Fi handshake |

---

## Real-World Usage Examples
```bash
# 1. Dictionary attack on NTLM hashes (-m 1000)
hashcat -m 1000 -a 0 ntlm.txt /usr/share/wordlists/rockyou.txt

# 2. Dictionary + Rules (vastly increases hit rate)
hashcat -m 0 -a 0 md5.txt rockyou.txt -r /usr/share/hashcat/rules/best64.rule

# 3. Mask attack: 4 lowercase letters + 4 digits (e.g., pass2026)
hashcat -m 0 -a 3 md5.txt ?l?l?l?l?d?d?d?d

# 4. Show cracked hashes from potfile
hashcat -m 1000 ntlm.txt --show
```
