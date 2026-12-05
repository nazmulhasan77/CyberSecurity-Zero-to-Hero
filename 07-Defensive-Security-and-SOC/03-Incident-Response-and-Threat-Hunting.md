# Incident Response & Threat Hunting

## 1. NIST / SANS Incident Response Lifecycle (PICERL)
1. **Preparation**: Deploy EDR/SIEM, maintain offline backups, define escalation playbooks and communication plans.
2. **Identification**: Triage alerts, distinguish True Positives from False Positives, determine scope (affected hosts/accounts) and **IOCs** (Indicators of Compromise: hashes, IPs, domains).
3. **Containment**:
   - *Short-term*: Network-isolate compromised host via EDR, disable compromised user accounts, block C2 IPs/domains.
   - *Long-term*: Apply temporary firewall/WAF rules while preserving forensic evidence (memory dump, disk image).
4. **Eradication**: Remove malware, scheduled tasks, registry Run keys, webshells, and unauthorized SSH keys; patch the root-cause vulnerability.
5. **Recovery**: Restore from verified clean backups, reset credentials (`krbtgt` twice if AD was compromised), and monitor closely.
6. **Lessons Learned**: Conduct a blameless post-incident review and write new SIEM/Sigma/YARA detections so the attack cannot recur undetected.

---

## 2. Threat Hunting & MITRE ATT&CK
Unlike reactive alert triage, **Threat Hunting** proactively searches for hidden adversaries assuming breach.
- **MITRE ATT&CK**: Standard matrix of adversary Tactics (Initial Access, Execution, Persistence, Privilege Escalation, Defense Evasion, Credential Access, Lateral Movement, Exfiltration) and Techniques (e.g., `T1059.001` PowerShell).
- **Pyramid of Pain** (from easiest to hardest for attackers to change):
  1. Hash Values (Trivial)
  2. IP Addresses (Easy)
  3. Domain Names (Simple)
  4. Network/Host Artifacts (Annoying)
  5. Tools (Challenging)
  6. **TTPs — Tactics, Techniques & Procedures** (Tough — hunt here!)
