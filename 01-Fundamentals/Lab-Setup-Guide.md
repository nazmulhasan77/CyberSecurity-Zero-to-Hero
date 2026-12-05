# Home Lab Setup Guide

> [!IMPORTANT]
> Always run vulnerable VMs on an **isolated Host-Only or Internal Network** — never expose them directly to the internet.

## 1. Hypervisor
- **VirtualBox** (Free, cross-platform): https://www.virtualbox.org/
- **VMware Workstation Player / Pro**: https://www.vmware.com/

## 2. Attacker Machine
- **Kali Linux** (Pre-built VM image): https://www.kali.org/get-kali/#kali-virtual-machines
- **Parrot Security OS**: https://www.parrotsec.org/download/

## 3. Vulnerable Practice Targets
- **OWASP Juice Shop** (Modern Web App):
  ```bash
  docker run --rm -p 3000:3000 bkimminich/juice-shop
  ```
- **DVWA (Damn Vulnerable Web Application)**:
  ```bash
  docker run --rm -p 8080:80 vulnerables/web-dvwa
  ```
- **Metasploitable 2 / 3** (Network & System Exploitation VM)
- **Active Directory Lab**: Windows Server (DC) + Windows 10/11 Client on Host-Only network.
