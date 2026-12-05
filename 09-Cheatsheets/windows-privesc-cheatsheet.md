# Windows Privilege Escalation Cheatsheet

```powershell
whoami /all
systeminfo
net user
net localgroup administrators
wmic service get name,displayname,pathname,startmode | findstr /i "auto"
reg query HKCU\SOFTWARE\Policies\Microsoft\Windows\Installer /v AlwaysInstallElevated
```
