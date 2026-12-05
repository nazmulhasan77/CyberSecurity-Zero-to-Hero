# CyberSecurity — বেসিক থেকে অ্যাডভান্সড (বাংলা গাইড)

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)
[![CI Check](https://github.com/nazmulhasan77/CyberSecurity-Zero-to-Hero/actions/workflows/ci.yml/badge.svg)](https://github.com/nazmulhasan77/CyberSecurity-Zero-to-Hero/actions/workflows/ci.yml)
[![English README](https://img.shields.io/badge/README-English-blue.svg)](./README.md)

> সাইবার সিকিউরিটির **বেসিক থেকে অ্যাডভান্সড** পর্যন্ত সম্পূর্ণ শেখার রিপোজিটরি — এখানে ইংরেজি ও বাংলা নোট, OWASP Top 10, ১০টি জরুরি টুলের গাইড, YARA/Sigma ডিটেকশন রুলস, CTF মাস্টার গাইড এবং Python প্র্যাকটিস স্ক্রিপ্ট রয়েছে।

> [!IMPORTANT]
> **সতর্কতা (Ethical Disclaimer)**: এই রিপোজিটরির সব কনটেন্ট শুধুমাত্র **শিক্ষা** ও **অনুমোদিত সিকিউরিটি টেস্টিংয়ের** জন্য। অনুমতি ছাড়া কখনোই কোনো সিস্টেম বা নেটওয়ার্কে টেস্টিং করবেন না।

---

## কীভাবে শুরু করবেন?
1. **একদম নতুন হলে**: [01-Fundamentals/](./01-Fundamentals/) দিয়ে শুরু করুন, পিসিতে ল্যাব সেটআপের জন্য [Lab-Setup-Guide.md](./01-Fundamentals/Lab-Setup-Guide.md) দেখুন এবং [PROGRESS.md](./PROGRESS.md)-এ নিজের শেখার প্রগ্রেস ট্র্যাক করুন।
2. **টুলস ও CTF প্র্যাকটিস**: [09-Cheatsheets/Tools-Guide/](./09-Cheatsheets/Tools-Guide/) ও [10-Labs-and-Writeups/](./10-Labs-and-Writeups/) দেখুন।
3. **Python প্র্যাকটিস**: [11-Scripts-and-Tools/](./11-Scripts-and-Tools/)-এ থাকা স্ক্রিপ্ট ও ইন্টারেক্টিভ কুইজ (`cyber_quiz.py`) চালিয়ে দেখুন।

---

## সম্পূর্ণ মডিউল তালিকা

| # | মডিউল | লেভেল | মূল বিষয়সমূহ |
|---|-------|-------|-------------|
| 01 | [01-Fundamentals](./01-Fundamentals/) | Basic | নেটওয়ার্কিং, Linux/Windows CLI, হার্ডওয়্যার, সফটওয়্যার, ওয়েব বেসিক, ইংরেজি+বাংলা নোট |
| 02 | [02-Reconnaissance-and-OSINT](./02-Reconnaissance-and-OSINT/) | Basic → Intermediate | OSINT, Google Dorking, Shodan, Nmap, Hydra, Gobuster |
| 03 | [03-Web-Application-Security](./03-Web-Application-Security/) | Intermediate | OWASP Top 10 (2025), SQLi, XSS, IDOR, SSRF, Burp Suite |
| 04 | [04-Cryptography-and-PKI](./04-Cryptography-and-PKI/) | Intermediate | AES, RSA, Hashing, TLS 1.3, PKI, John the Ripper |
| 05 | [05-System-and-Network-Exploitation](./05-System-and-Network-Exploitation/) | Intermediate → Advanced | CVE/CVSS, Shells, Metasploit, Linux & Windows Privilege Escalation |
| 06 | [06-Active-Directory-Security](./06-Active-Directory-Security/) | Advanced | Kerberos, NTLM, BloodHound, Kerberoasting, AD Hardening |
| 07 | [07-Defensive-Security-and-SOC](./07-Defensive-Security-and-SOC/) | Intermediate → Advanced | SIEM, Logs, Wireshark, IDS, Incident Response, YARA & Sigma Rules |
| 08 | [08-Malware-Analysis-and-Reverse-Engineering](./08-Malware-Analysis-and-Reverse-Engineering/) | Advanced | Static/Dynamic Analysis, x86/x64 Assembly, Ghidra |
| 09 | [09-Cheatsheets](./09-Cheatsheets/) | Reference | ১০টি টুল গাইড, PrivEsc, Payloads & Wordlists, Wireshark |
| 10 | [10-Labs-and-Writeups](./10-Labs-and-Writeups/) | Practice | CTF মাস্টার PDF, Writeup ও Pentest রিপোর্ট টেমপ্লেট |
| 11 | [11-Scripts-and-Tools](./11-Scripts-and-Tools/) | Practice | Python সিকিউরিটি স্ক্রিপ্ট, স্যাম্পল ডাটা ও টার্মিনাল কুইজ |
| 12 | [12-Cloud-and-Container-Security](./12-Cloud-and-Container-Security/) | Intermediate → Advanced | AWS/Azure IAM, S3, Docker & Kubernetes Security |
| 13 | [13-API-and-Mobile-Security](./13-API-and-Mobile-Security/) | Intermediate → Advanced | OWASP API Top 10, JWT, Android APK Security |
| 14 | [14-Wireless-Security](./14-Wireless-Security/) | Intermediate → Advanced | Wi-Fi প্রোটোকল, 4-Way Handshake, Aircrack-ng |
