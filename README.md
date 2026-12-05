# CyberSecurity — Basic to Advanced

![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
[![CI Check](https://github.com/nazmulhasan77/CyberSecurity-Zero-to-Hero/actions/workflows/ci.yml/badge.svg)](https://github.com/nazmulhasan77/CyberSecurity-Zero-to-Hero/actions/workflows/ci.yml)
![Modules](https://img.shields.io/badge/Modules-14-blue.svg)
[![Bengali Guide](https://img.shields.io/badge/README-%E0%A6%AC%E0%A6%BE%E0%A6%82%E0%A6%B2%E0%A6%BE-orange.svg)](./README_BN.md)
![Focus](https://img.shields.io/badge/Focus-OffSec%20%7C%20BlueTeam%20%7C%20CTF-red.svg)

> A complete, structured Cyber Security learning repository from **Fundamentals** to **Advanced** — featuring study notes (English & Bengali), OWASP Top 10, tool guides, YARA/Sigma detection rules, CTF master guides, lab templates, and educational Python security scripts.

> [!IMPORTANT]
> **Ethical Disclaimer**: Everything in this repository is strictly for **educational purposes** and **authorized security testing**. Never test systems or networks without explicit written permission.

---

## Visual Learning Roadmap

```mermaid
flowchart LR
    A["01 Fundamentals"] --> B["02 Recon & OSINT"]
    B --> C["03 Web Security"]
    B --> D["04 Crypto & PKI"]
    C --> E["05 Exploitation & PrivEsc"]
    D --> E
    E --> F["06 Active Directory"]
    A --> G["07 Defensive & SOC"]
    G --> H["08 Malware & RE"]
    C --> I["13 API & Mobile"]
    E --> J["14 Wireless Security"]
    A --> K["12 Cloud & Containers"]
```

---

## Quick Start: How to Use This Repo
- **Complete Beginner**: Start with `01-Fundamentals/` (including [Lab-Setup-Guide.md](./01-Fundamentals/Lab-Setup-Guide.md)) and track your progress in [PROGRESS.md](./PROGRESS.md).
- **Tool Practice & CTF**: Check [09-Cheatsheets/Tools-Guide/](./09-Cheatsheets/Tools-Guide/), [10-Labs-and-Writeups/](./10-Labs-and-Writeups/), and run the scripts in [11-Scripts-and-Tools/](./11-Scripts-and-Tools/).
- **Blue Team / SOC**: Explore [07-Defensive-Security-and-SOC/](./07-Defensive-Security-and-SOC/) and [Detection-Rules/](./07-Defensive-Security-and-SOC/Detection-Rules/).

---

## Learning Path & Repository Structure

| # | Module | Level | Topics Covered |
|---|--------|-------|----------------|
| 01 | [01-Fundamentals](./01-Fundamentals/) | Basic | Networking, Linux & Windows CLI, Hardware, Software, Web Basics, EN+BN Notes |
| 02 | [02-Reconnaissance-and-OSINT](./02-Reconnaissance-and-OSINT/) | Basic → Intermediate | OSINT, Google Dorking, Shodan, Nmap, Hydra, Gobuster |
| 03 | [03-Web-Application-Security](./03-Web-Application-Security/) | Intermediate | OWASP Top 10 (2025), SQLi, XSS, IDOR, SSRF, Burp Suite |
| 04 | [04-Cryptography-and-PKI](./04-Cryptography-and-PKI/) | Intermediate | AES, RSA, Hashing, HMAC, TLS Handshake, John the Ripper |
| 05 | [05-System-and-Network-Exploitation](./05-System-and-Network-Exploitation/) | Intermediate → Advanced | CVEs, Shells, Metasploit, Linux & Windows Privilege Escalation |
| 06 | [06-Active-Directory-Security](./06-Active-Directory-Security/) | Advanced | Kerberos, NTLM, BloodHound, Kerberoasting, Hardening |
| 07 | [07-Defensive-Security-and-SOC](./07-Defensive-Security-and-SOC/) | Intermediate → Advanced | SIEM, Logs, Wireshark, IDS, IR, YARA & Sigma Rules |
| 08 | [08-Malware-Analysis-and-Reverse-Engineering](./08-Malware-Analysis-and-Reverse-Engineering/) | Advanced | Static/Dynamic Analysis, x86/x64 Assembly, Ghidra |
| 09 | [09-Cheatsheets](./09-Cheatsheets/) | Reference | 10 Tool Guides, PrivEsc, Payloads & Wordlists, Wireshark |
| 10 | [10-Labs-and-Writeups](./10-Labs-and-Writeups/) | Practice | CTF Master PDFs, Writeup & Pentest Report Templates |
| 11 | [11-Scripts-and-Tools](./11-Scripts-and-Tools/) | Practice | Python Security Scripts + Sample Data |
| 12 | [12-Cloud-and-Container-Security](./12-Cloud-and-Container-Security/) | Intermediate → Advanced | AWS/Azure IAM, S3, Docker & Container Security |
| 13 | [13-API-and-Mobile-Security](./13-API-and-Mobile-Security/) | Intermediate → Advanced | OWASP API Top 10, JWT, Android APK Analysis |
| 14 | [14-Wireless-Security](./14-Wireless-Security/) | Intermediate → Advanced | Wi-Fi Protocols, 4-Way Handshake, Aircrack-ng |

---

## Additional Files
- [PROGRESS.md](./PROGRESS.md) — Personal learning progress checklist.
- [RESOURCES.md](./RESOURCES.md) — Practice platforms, frameworks, and certifications roadmap.
- [CONTRIBUTING.md](./CONTRIBUTING.md) — How to add notes, writeups, and scripts.
- [LICENSE](./LICENSE) — MIT License.
