# Active Directory Attacks & Defense

| Attack | How It Works | Tools | Defense / Mitigation |
|--------|--------------|-------|----------------------|
| **LLMNR / NBT-NS Poisoning** | Spoofs broadcast name resolution responses on local LAN to capture Net-NTLMv2 hashes | `Responder` | Disable LLMNR & NBT-NS via GPO; enforce SMB Signing |
| **AS-REP Roasting** | Requests TGTs for accounts with *Do not require Kerberos preauthentication* set; cracks encrypted part offline | `Impacket GetNPUsers.py`, `Rubeus` | Ensure Kerberos pre-auth is enabled for all users |
| **Kerberoasting** | Any domain user requests a TGS for accounts with SPNs (Service Principal Names) and cracks the RC4/AES ticket offline | `Impacket GetUserSPNs.py`, `hashcat -m 13100` | Use **gMSA** (Group Managed Service Accounts) or 25+ char random passwords; enforce AES encryption |
| **Pass-the-Hash (PtH)** | Authenticates over SMB/WinRM using the user's NTLM hash directly without knowing the plaintext password | `nxc smb`, `evil-winrm`, `impacket-psexec` | Add sensitive accounts to **Protected Users** group; enable Credential Guard; restrict local admin reuse (LAPS) |
| **ACL / Delegation Abuse** | Abuses `GenericAll`, `WriteDacl`, `ForceChangePassword`, or Unconstrained Delegation to take over targets | `BloodHound`, `dacledit.py` | Audit AD ACLs regularly; disable Unconstrained Delegation |
| **DCSync** | Impersonates a Domain Controller (`DS-Replication-Get-Changes-All`) to dump all domain password hashes from `NTDS.dit` | `impacket-secretsdump`, `Mimikatz` | Strictly limit replication rights to Domain Controllers only |
| **Golden Ticket** | Forges any TGT using the compromised `krbtgt` account hash for persistent domain-wide access | `Mimikatz`, `impacket-ticketer` | Rotate the `krbtgt` password **twice** after an incident; monitor for anomalous TGT lifetimes |
