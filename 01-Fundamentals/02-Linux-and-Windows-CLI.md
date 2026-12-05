# Linux & Windows CLI Essentials

## Linux Essentials
```bash
# Navigation & Files
pwd && ls -la
find / -name "config*" 2>/dev/null
grep -rn "password" /etc/ 2>/dev/null

# Permissions
chmod 600 id_rsa            # Owner read/write only
chown user:group file.txt

# Users & Processes
id && whoami
ps aux | grep apache
systemctl status ssh
```

## Windows (PowerShell / CMD) Essentials
```powershell
whoami /all                 # Current user, groups, privileges
systeminfo                  # OS version, patches, architecture
Get-NetTCPConnection        # Active network connections
Get-Service                 # List services
Get-Process                 # Running processes
net user                    # List local users
```
