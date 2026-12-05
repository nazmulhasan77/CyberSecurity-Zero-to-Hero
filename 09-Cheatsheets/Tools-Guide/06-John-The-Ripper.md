# John the Ripper — Complete Guide

- **Official Link**: https://www.openwall.com/john/ | https://github.com/openwall/john
- **Category**: Offline Password & Hash Cracker (CPU)
- **Install**: `sudo apt install john` (Jumbo version recommended on Kali)

---

## Core Workflow
1. Identify the hash format (using `hashid` or `haiti`).
2. Crack with a wordlist (and optional mutation rules like `--rules`).
3. View cracked passwords anytime with `--show`.

---

## `*2john` File Converters (Extracting Hashes from Files)
John includes dozens of utilities to turn encrypted files/keys into crackable hashes:
```bash
ssh2john id_rsa > id_rsa.hash             # Private SSH key passphrase
zip2john secret.zip > zip.hash            # Password-protected ZIP
rar2john secret.rar > rar.hash            # Password-protected RAR
keepass2john vault.kdbx > kdbx.hash       # KeePass database
unshadow /etc/passwd /etc/shadow > unshadowed.txt
```

---

## Real-World Usage Examples
```bash
# 1. Auto-detect format and crack with rockyou
john --wordlist=/usr/share/wordlists/rockyou.txt hashes.txt

# 2. Force specific format (common formats: raw-md5, raw-sha256, NT, sha512crypt, bcrypt)
john --format=raw-md5 --wordlist=rockyou.txt md5.txt

# 3. Apply mangling rules (capitalization, appending numbers/symbols)
john --wordlist=rockyou.txt --rules=Jumbo hashes.txt

# 4. Show previously cracked passwords (stored in ~/.john/john.pot)
john --show hashes.txt
```
