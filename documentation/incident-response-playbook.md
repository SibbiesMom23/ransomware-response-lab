# Ransomware Incident Response Playbook

## Document Control

| Field | Value |
|-------|-------|
| Document Version | 1.0 |
| Last Updated | 2024 |
| Purpose | Ransomware IR training lab |
| Classification | Training Material |

---

## Executive Summary

This playbook provides step-by-step procedures for responding to a ransomware incident. It follows the NIST Incident Response framework: Preparation, Detection & Analysis, Containment/Eradication/Recovery, and Post-Incident Activity.

**IMPORTANT**: This is a training document. In a real incident, follow your organization's official IR procedures.

---

## Phase 1: Preparation

### Pre-Incident Checklist

- [ ] Backup strategy implemented and tested
- [ ] Network segmentation documented
- [ ] Admin credentials secured and rotated
- [ ] Endpoint protection deployed
- [ ] Incident response team identified
- [ ] Communication plan established
- [ ] Baseline documentation created

### Required Resources

- IR team contact information
- Network diagrams
- System inventory
- Backup locations and procedures
- Forensic tools
- Offline communication methods

---

## Phase 2: Detection & Analysis

### Initial Detection Indicators

**Common ransomware indicators:**
- Files with unusual extensions (.encrypted, .locked, .crypto)
- Ransom notes on desktop or in directories
- Mass file modifications in short timeframe
- Inability to open documents
- Performance degradation
- Unusual network traffic to unknown IPs
- Disabled security tools or services

### Immediate Actions (First 5 Minutes)

**1. VERIFY THE INCIDENT**
```
- Confirm ransomware activity (not system failure)
- Note the time of detection
- Identify the initially detected system
```

**2. ALERT**
```
- Notify IR team lead
- Do NOT alert entire organization yet (prevent panic)
- Preserve evidence - do NOT reboot systems yet
```

**3. PHOTOGRAPH EVIDENCE**
```
- Take photos of ransom notes
- Screenshot file listings showing encrypted extensions
- Document any error messages
- Note any bitcoin addresses or contact information
```

### Detailed Analysis Checklist

- [ ] Document current time and who reported the incident
- [ ] Identify patient zero (first infected system)
- [ ] Determine ransomware variant if possible
- [ ] Check ransom note for identifying information
- [ ] Estimate number of affected systems
- [ ] Identify critical systems/data impacted
- [ ] Check if backups are accessible and clean
- [ ] Review recent logs for IoCs
- [ ] Determine likely infection vector

### Evidence Collection

**For each affected system:**
1. Document system name, IP address, user
2. Take screenshots of ransom note
3. Save copy of ransom note (don't open on production system)
4. List sample encrypted files
5. Note last successful backup timestamp
6. Document any unusual processes or network connections

---

## Phase 3: Containment

### Immediate Containment (CRITICAL)

**Primary Goal**: Stop the spread

**Step 1: Network Isolation**
```
Priority Order:
1. Disconnect affected systems from network (pull cables if necessary)
2. Disable WiFi on affected systems
3. Isolate network segments if possible
4. Block known C2 domains/IPs at firewall
```

**Step 2: Account Protection**
```
- Disable compromised user accounts
- Force password resets for affected users
- Enable MFA if not already active
- Audit privileged account access
- Check for unauthorized account creation
```

**Step 3: System Isolation**
```
For each infected system:
- Disconnect from network (verify disconnection)
- Do NOT power off (preserves memory forensics)
- Tag with incident ID and timestamp
- Move to quarantine network if available
```

### Containment Validation Checklist

- [ ] All infected systems disconnected from network
- [ ] No new infections detected in last 30 minutes
- [ ] Affected user accounts disabled
- [ ] Network traffic to C2 servers blocked
- [ ] Backup systems verified as isolated and clean
- [ ] IR team briefed on containment status

### Short-term Containment Actions

**System Hardening:**
- Apply critical security patches to unaffected systems
- Update AV/EDR signatures
- Enable additional logging
- Restrict RDP and SMB access
- Implement application whitelisting if possible

**Monitoring:**
- Deploy additional endpoint monitoring
- Watch for lateral movement attempts
- Monitor privileged account usage
- Check backup system access logs

---

## Phase 4: Eradication

### Malware Removal Strategy

**Option 1: System Rebuild (RECOMMENDED)**
```
1. Backup encrypted files for potential future decryption
2. Wipe and rebuild from known-good image
3. Apply all security patches before rejoining network
4. Restore data from clean backups
5. Validate restoration before production use
```

**Option 2: In-Place Cleaning (Only if rebuild not possible)**
```
1. Boot into safe mode or from live USB
2. Run multiple AV/anti-malware tools
3. Check for persistence mechanisms
4. Remove malware artifacts
5. Validate system integrity
```

### Eradication Checklist

- [ ] All malware processes terminated
- [ ] Persistence mechanisms removed (scheduled tasks, registry keys)
- [ ] Malicious files deleted
- [ ] Unauthorized accounts removed
- [ ] Systems patched to prevent re-infection
- [ ] Security tools re-enabled and updated
- [ ] System integrity verified

### Root Cause Analysis

**Determine infection vector:**
- [ ] Phishing email (check email logs)
- [ ] Compromised RDP (check authentication logs)
- [ ] Vulnerable software (check patch status)
- [ ] Malicious website (check proxy logs)
- [ ] USB device (check physical access logs)
- [ ] Supply chain compromise

**Document vulnerabilities exploited:**
- Software version
- Missing patches
- Configuration weaknesses
- User behaviors

---

## Phase 5: Recovery

### Recovery Planning

**Prioritization Matrix:**
1. Critical business systems
2. Customer-facing services
3. Internal infrastructure
4. Non-critical systems

**Pre-Recovery Validation:**
- [ ] Verify malware completely eradicated
- [ ] Confirm backups are clean and complete
- [ ] Test backup restoration process
- [ ] Validate system images are malware-free
- [ ] Ensure security controls operational

### System Restoration Procedures

**For Each System:**

**1. Preparation**
```
- Document system name and purpose
- Identify backup source and timestamp
- Verify backup integrity
- Prepare clean OS image
```

**2. Rebuild**
```
- Wipe system completely
- Install clean OS from verified source
- Apply all security patches
- Install and configure security tools
- Harden system configuration
```

**3. Data Restoration**
```
- Restore data from pre-infection backup
- Verify file integrity
- Check for any encrypted files
- Validate application functionality
- Test data accessibility
```

**4. Validation**
```
- Run AV/malware scan
- Verify all services functioning
- Test user access
- Confirm network connectivity
- Document restoration completion
```

**5. Production Return**
```
- Monitor for 24-48 hours in test environment
- Gradual return to production
- Enhanced monitoring for 30 days
- User acceptance testing
```

### Data Recovery Options

**Priority Order:**
1. Restore from clean backups (PREFERRED)
2. Restore from shadow copies (if available)
3. Use decryption tools (if available for variant)
4. Contact cybersecurity vendors
5. **NEVER pay ransom** (funds criminal activity, no guarantee)

### Recovery Validation Checklist

- [ ] All critical systems restored and functional
- [ ] User access restored and validated
- [ ] Data integrity verified
- [ ] Security controls operational
- [ ] No malware detected in post-recovery scans
- [ ] Enhanced monitoring active
- [ ] Users notified of restoration completion

---

## Phase 6: Post-Incident Activity

### Lessons Learned Meeting

**Schedule within 1 week of recovery**

**Attendees:**
- IR team members
- IT management
- Security team
- Affected business units

**Discussion Topics:**
1. What happened? (timeline)
2. What worked well?
3. What could be improved?
4. What gaps were identified?
5. What actions prevent recurrence?

### Post-Incident Documentation

**Required Documents:**
- [ ] Complete incident timeline
- [ ] Root cause analysis
- [ ] Impact assessment report
- [ ] Recovery procedures used
- [ ] Lessons learned summary
- [ ] Improvement recommendations

### Improvement Actions

**Technical Improvements:**
- Patch management enhancement
- Backup strategy improvements
- Network segmentation
- Email filtering improvements
- EDR deployment/enhancement
- MFA implementation

**Process Improvements:**
- IR playbook updates
- Training program development
- Communication plan refinement
- Escalation procedure updates

**Policy Updates:**
- Acceptable use policy
- Password policy
- Remote access policy
- Backup retention policy

---

## Communication Templates

### Initial Notification (Internal)

```
SUBJECT: SECURITY INCIDENT - Ransomware Detected

PRIORITY: HIGH

A ransomware incident has been detected and contained. The incident response team is actively working on recovery.

IMMEDIATE ACTIONS REQUIRED:
- Report any unusual file activity immediately
- Do NOT open suspicious emails
- Verify backup status of critical data
- Contact IR team with questions: [contact info]

STATUS: Contained, recovery in progress
NEXT UPDATE: [timeframe]

IR Team Lead: [name]
```

### User Communication (Post-Recovery)

```
SUBJECT: System Restoration Complete - Security Incident Update

Your system has been restored following a security incident.

WHAT HAPPENED:
A ransomware infection affected some systems. Your data has been restored from backups.

WHAT YOU NEED TO DO:
1. Reset your password: [link]
2. Verify your files are accessible
3. Report any missing data to: [contact]
4. Complete security awareness training: [link]

PROTECTION GOING FORWARD:
- Be cautious with email attachments
- Verify sender before opening links
- Report suspicious emails
- Keep systems updated

Questions? Contact: [helpdesk]
```

---

## Metrics & KPIs

### Incident Response Metrics

- **Detection Time**: Time from infection to detection
- **Containment Time**: Time from detection to containment
- **Recovery Time**: Time from containment to full recovery
- **Systems Affected**: Number of endpoints/servers impacted
- **Data Loss**: Amount of data lost/unrecoverable
- **Business Impact**: Hours of downtime, revenue impact

### Target Response Times

| Phase | Target Time |
|-------|-------------|
| Initial Detection to Alert | < 15 minutes |
| Alert to Containment Start | < 30 minutes |
| Containment Complete | < 2 hours |
| Recovery Plan Approved | < 4 hours |
| Critical Systems Restored | < 24 hours |
| Full Recovery | < 72 hours |

---

## Tools & Resources

### Recommended Tools

**Analysis & Forensics:**
- Sysinternals Suite (Windows)
- Autoruns
- Process Explorer
- TCPView
- Event log analyzers

**Malware Analysis:**
- VirusTotal
- Hybrid Analysis
- Any.run sandbox

**Recovery:**
- Shadow Explorer (shadow copy recovery)
- Recuva (file recovery)
- TestDisk (partition recovery)

**Decryption:**
- No More Ransom Project (https://www.nomoreransom.org/)
- Vendor-specific decryptors

### External Resources

- CISA Ransomware Guide: https://www.cisa.gov/stopransomware
- NIST Incident Response Guide: SP 800-61
- SANS Ransomware Response: https://www.sans.org/
- Local FBI field office for reporting

---

## Lab-Specific Notes

**For Training Purposes:**

This playbook is designed for use in a controlled lab environment. The ransomware simulator:
- Only affects files in the designated test directory
- Uses reversible encryption
- Stores the decryption key in simulation_logs/
- Does not spread or cause real damage

**Training Objectives:**
1. Practice incident detection and analysis
2. Execute containment procedures
3. Perform impact assessment
4. Document findings and actions
5. Follow recovery procedures
6. Complete post-incident review

**Lab Scenario Progression:**
1. Run simulator to "infect" test system
2. Detect the "infection"
3. Follow this playbook step-by-step
4. Document all actions taken
5. Perform recovery using provided tools
6. Complete remediation report

---

## Appendix: Quick Reference

### Ransomware Do's and Don'ts

**DO:**
- ✅ Disconnect infected systems immediately
- ✅ Preserve evidence
- ✅ Document everything
- ✅ Use clean backups for recovery
- ✅ Report to law enforcement
- ✅ Learn and improve defenses

**DON'T:**
- ❌ Pay the ransom
- ❌ Reboot infected systems prematurely
- ❌ Connect backups to infected systems
- ❌ Use decryptors from attackers
- ❌ Delay containment actions
- ❌ Panic or rush decisions

### Emergency Contacts (Lab)

```
IR Team Lead: [Your Name]
Lab Administrator: [Contact]
Training Coordinator: [Contact]

Emergency Shutdown: [Procedure]
Backup Access: [Location/Procedure]
```

---

**Document End**

*This playbook should be reviewed and updated regularly based on lessons learned and evolving threats.*
