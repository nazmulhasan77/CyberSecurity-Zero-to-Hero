# SIEM & Log Analysis

## Key Windows Event IDs
- `4624` / `4625` — Successful / Failed logon
- `4688` — Process creation (enable command-line logging)
- `4720` — User account created
- `1102` — Audit log cleared (high-priority alert)

## Key Linux Logs
- `/var/log/auth.log` (Debian/Ubuntu) or `/var/log/secure` (RHEL) — SSH & sudo events
- `/var/log/syslog` — General system messages
- `/var/log/apache2/` or `/var/log/nginx/` — Web access & error logs
