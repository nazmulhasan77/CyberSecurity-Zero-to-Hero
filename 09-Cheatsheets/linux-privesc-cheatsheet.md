# Linux Privilege Escalation Cheatsheet

```bash
id && uname -a && cat /etc/os-release
sudo -l
find / -perm -4000 -type f 2>/dev/null   # SUID binaries
getcap -r / 2>/dev/null                  # Capabilities
cat /etc/crontab                         # Scheduled tasks
ss -tulnp                                # Internal listening ports
```
