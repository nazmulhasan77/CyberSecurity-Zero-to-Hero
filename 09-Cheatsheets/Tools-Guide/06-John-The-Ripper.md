# John the Ripper

- **Official Link**: https://www.openwall.com/john/
- **Category**: Offline Password & Hash Cracker
- **Install**: `sudo apt install john`

## Practical Examples
```bash
# 1. Crack a hash with a wordlist
john --wordlist=/usr/share/wordlists/rockyou.txt hashes.txt

# 2. Specify hash format (e.g. raw-md5, sha256crypt, NT)
john --format=raw-md5 --wordlist=rockyou.txt md5_hashes.txt

# 3. Show already-cracked passwords
john --show hashes.txt

# 4. Convert SSH key or ZIP/RAR to John format
ssh2john id_rsa > id_rsa.hash
zip2john secret.zip > zip.hash
john --wordlist=rockyou.txt id_rsa.hash
```
