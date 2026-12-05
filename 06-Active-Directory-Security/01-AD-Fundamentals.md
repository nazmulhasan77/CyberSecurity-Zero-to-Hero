# Active Directory (AD) Fundamentals

Over 90% of Fortune 500 enterprises rely on Microsoft **Active Directory** for centralized identity, authentication, and policy management.

---

## 1. Core Building Blocks
- **Domain**: Logical boundary of users, groups, computers, and policies sharing a common AD database (`NTDS.dit`).
- **Tree & Forest**: A collection of domains sharing a contiguous namespace forms a **Tree**; one or more trees sharing a common schema and Global Catalog form a **Forest** (the true security boundary).
- **Domain Controller (DC)**: The authoritative server running AD Domain Services (AD DS), Kerberos KDC, and LDAP.
- **Organizational Units (OUs) & GPOs**: Containers for organizing objects and applying **Group Policy Objects** (security settings, software deployment, scripts).

---

## 2. Authentication Protocols
### Kerberos (Default & Ticket-Based)
1. User authenticates to the **KDC** (AS-REQ / AS-REP) and receives a **TGT (Ticket Granting Ticket)**.
2. To access a service (e.g., SMB or SQL), the user presents the TGT (TGS-REQ / TGS-REP) to get a **TGS (Service Ticket)** encrypted with that service account's NTLM hash.
3. User presents the TGS to the target service.

### NTLM (Legacy Challenge-Response)
- Uses the user's **NT hash** (no plaintext password needed over the wire, but vulnerable to **Pass-the-Hash** and **NTLM Relay** attacks).

---

## 3. Enumeration & Attack Path Mapping
- **PowerView** (`PowerView.ps1`) / **NetExec (`nxc`)**: Enumerate domain users, groups, shares, and ACLs.
- **BloodHound**: Visualizes AD relationships and shortest attack paths to `Domain Admins`:
  ```bash
  bloodhound-python -u user -p 'Password123' -d corp.local -ns 10.10.10.5 -c All
  ```
