# Active Directory Attacks & Defense

| Attack | Mechanism | Defense |
|--------|-----------|---------|
| **AS-REP Roasting** | Request TGT for users without Kerberos pre-auth | Enable Kerberos pre-authentication |
| **Kerberoasting** | Request TGS for service accounts (SPNs) & crack offline | Use gMSA or 25+ char random passwords |
| **Pass-the-Hash (PtH)** | Authenticate using NTLM hash without plaintext password | Disable NTLM where possible, use Protected Users group |
| **DCSync** | Replicate AD password hashes using `DS-Replication-Get-Changes` | Restrict Domain Admin & replication permissions |
