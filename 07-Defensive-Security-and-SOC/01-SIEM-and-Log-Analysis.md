# SIEM & Log Analysis

A **SIEM (Security Information and Event Management)** platform (Splunk, Wazuh, Elastic SIEM, Microsoft Sentinel) aggregates logs from endpoints, servers, firewalls, and cloud services to detect threats in real time.

---

## 1. Critical Windows Event IDs
| Event ID | Log Source | Meaning & SOC Relevance |
|----------|-----------|-------------------------|
| `4624` / `4625` | Security | Successful / Failed logon (look for Logon Type `3` Network or `10` RDP brute-force) |
| `4648` | Security | Logon using explicit credentials (`runas` / lateral movement) |
| `4688` | Security | Process creation (enable Command-Line Auditing!) |
| `4720` / `4732` | Security | New user created / User added to security-enabled local group (e.g., `Administrators`) |
| `7045` | System | New Windows Service installed (common persistence / PsExec indicator) |
| `1102` | Security | Audit log cleared (high-severity anti-forensics alert) |
| **Sysmon `1` / `3` / `11`** | Sysmon | Process Create (with hashes), Network Connect, FileCreate |

---

## 2. Critical Linux Log Sources
- `/var/log/auth.log` (Debian/Ubuntu) or `/var/log/secure` (RHEL/CentOS) — SSH logins, failed passwords, `sudo` usage.
- `/var/log/syslog` or `journalctl` — System daemon events & service failures.
- `/var/log/nginx/access.log` & `error.log` — Web scanners, SQLi/XSS attempts, webshell POST requests.
- `~/.bash_history` — Commands executed by users.

### Useful Linux Log Triage One-Liners
```bash
grep "Failed password" /var/log/auth.log | awk '{print $(NF-3)}' | sort | uniq -c | sort -nr | head
grep "404\|500" /var/log/nginx/access.log | awk '{print $1}' | sort | uniq -c | sort -nr
```
