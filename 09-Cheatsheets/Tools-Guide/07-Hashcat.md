# Hashcat

- **Official Link**: https://hashcat.net/hashcat/
- **Category**: GPU-Accelerated Password Recovery
- **Install**: `sudo apt install hashcat`

## Common Hash Modes (`-m`)
- `0` — MD5
- `100` — SHA1
- `1000` — NTLM
- `1400` — SHA256
- `1800` — sha512crypt (`$6$`)
- `3200` — bcrypt (`$2a$`)
- `13100` — Kerberoast (`krb5tgs`)

## Practical Examples
```bash
# 1. Dictionary attack (-a 0) on MD5 (-m 0)
hashcat -m 0 -a 0 hashes.txt /usr/share/wordlists/rockyou.txt

# 2. Dictionary attack with rules
hashcat -m 1000 -a 0 ntlm.txt rockyou.txt -r /usr/share/hashcat/rules/best64.rule

# 3. Mask / Brute-force attack (-a 3) for 8-char lowercase+digits
hashcat -m 0 -a 3 hashes.txt ?l?l?l?l?d?d?d?d

# 4. Show cracked results
hashcat -m 0 hashes.txt --show
```
