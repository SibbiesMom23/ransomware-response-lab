# Ransomware Response & Remediation Lab

A comprehensive, hands-on training environment for practicing ransomware incident response, containment, recovery, and system restoration procedures. Built for defensive security training and portfolio development.

![Lab Type](https://img.shields.io/badge/Lab-Defensive%20Security-blue)
![Platform](https://img.shields.io/badge/Platform-Windows%2010%2F11-0078D6)
![Virtualization](https://img.shields.io/badge/Virtualization-VirtualBox-183A61)
![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB)

---

## 🎯 Project Overview

This lab simulates a ransomware incident in a safe, controlled environment, allowing you to practice the complete incident response lifecycle from detection through recovery. Perfect for building practical IR skills, preparing for security certifications, or demonstrating defensive capabilities for engineering/security positions.

### Why This Lab Matters

**For Career Development:**
- Demonstrates hands-on incident response experience
- Shows understanding of security operations
- Proves ability to work under pressure
- Exhibits systematic problem-solving approach
- Portfolio-ready project for resume/GitHub

**For Security Operations:**
- Practice without real-world consequences
- Understand ransomware attack patterns
- Develop muscle memory for IR procedures
- Test recovery and backup strategies
- Validate organizational IR plans

**For Engineering Roles:**
- System administration and recovery
- Backup and restore procedures
- Impact assessment and analysis
- Technical documentation skills
- Cross-functional collaboration (IR teams)

---

## 🌟 Key Features

### Safe Simulation Environment
- **No Real Malware**: Uses educational encryption simulator
- **Isolated Environment**: VirtualBox VM, no network required
- **Reversible**: Complete decryption capability with stored keys
- **Controlled Scope**: Only affects designated test files
- **Snapshots**: Instant reset to any previous state

### Comprehensive Training Scope
- ✅ **Detection & Analysis**: Identify and assess ransomware incidents
- ✅ **Containment**: Isolate infected systems and prevent spread
- ✅ **Impact Assessment**: Evaluate damage to endpoints, data, and operations
- ✅ **Recovery Planning**: Prioritize and execute system restoration
- ✅ **Documentation**: Create professional IR reports
- ✅ **Validation**: Verify restored system functionality

### Professional Documentation
- Incident Response Playbook (NIST framework-based)
- Remediation Report Templates
- Baseline documentation procedures
- Recovery and validation checklists
- Step-by-step VM setup guide

### Automated Tools
- **Test Data Generator**: Creates realistic dummy files
- **Ransomware Simulator**: Safe, controlled encryption
- **Impact Analyzer**: Assesses incident damage
- **Decryption Tool**: Recovers encrypted files
- **Evidence Collection**: Preserves forensic artifacts

---

## 📋 Table of Contents

- [Project Structure](#-project-structure)
- [Prerequisites](#-prerequisites)
- [Quick Start](#-quick-start)
- [Lab Scenarios](#-lab-scenarios)
- [Learning Objectives](#-learning-objectives)
- [Detailed Workflow](#-detailed-workflow)
- [Tools & Scripts](#-tools--scripts)
- [Documentation](#-documentation)
- [Troubleshooting](#-troubleshooting)
- [Skills Demonstrated](#-skills-demonstrated)
- [Future Enhancements](#-future-enhancements)
- [Contributing](#-contributing)
- [License](#-license)

---

## 📁 Project Structure

```
ransomware-response-lab/
├── README.md                              # This file
├── requirements.txt                       # Python dependencies
│
├── lab-setup/
│   └── vm-setup-guide.md                  # Complete VM setup instructions
│
├── simulation/
│   ├── ransomware-simulator.py            # Safe encryption simulator
│   └── test-data-generator.py             # Creates dummy test files
│
├── assessment/
│   └── impact-analyzer.py                 # Damage assessment tool
│
├── recovery/
│   └── decrypt-files.py                   # File decryption tool
│
└── documentation/
    ├── incident-response-playbook.md      # Complete IR procedures
    └── remediation-report-template.md     # Professional report template
```

---

## 🔧 Prerequisites

### Required

- **Virtualization Software**: VirtualBox (free)
  - Download: https://www.virtualbox.org/
- **Operating System**: Windows 10/11 (evaluation copy available)
  - Download: https://www.microsoft.com/en-us/evalcenter/
- **Python**: 3.8 or higher
  - Download: https://www.python.org/downloads/
- **Storage**: 40GB free space
- **RAM**: 8GB minimum (16GB recommended for host machine)

### Recommended

- Basic understanding of:
  - Windows operating system
  - Command line / PowerShell
  - Virtual machines
  - Python (for customization, not required for basic use)

---

## 🚀 Quick Start

### 1. Set Up Virtual Machine

Follow the comprehensive guide in `lab-setup/vm-setup-guide.md`:

```
1. Install VirtualBox
2. Create Windows 10/11 VM
3. Install Guest Additions
4. Install Python on VM
5. Transfer lab files
6. Create baseline snapshot
```

**Estimated Time**: 1-2 hours (mostly Windows installation)

### 2. Install Dependencies

On your Windows VM:

```powershell
cd C:\RansomwareLab
pip install -r requirements.txt
```

### 3. Run Your First Simulation

**Step 1: Generate Test Data**
```powershell
cd simulation
python test-data-generator.py --preset standard
```
- Creates ~36 dummy files in `test_files/`
- Includes documents, spreadsheets, images, etc.

**Step 2: Create Snapshot**
- VM > Machine > Take Snapshot
- Name: "Pre-Simulation"

**Step 3: Run Ransomware Simulator**
```powershell
python ransomware-simulator.py --confirm
```
- Encrypts test files
- Creates ransom note
- Logs all activity

**Step 4: Assess Impact**
```powershell
cd ..\assessment
python impact-analyzer.py
```
- Compares current state vs baseline
- Generates impact report
- Provides recommendations

**Step 5: Practice Recovery**
```powershell
cd ..\recovery
python decrypt-files.py --key ..\simulation\simulation_logs\encryption_key.txt
```
- Decrypts all files
- Validates recovery

**Step 6: Document Everything**
- Use `documentation/remediation-report-template.md`
- Fill out incident details
- Practice professional documentation

---

## 🎓 Lab Scenarios

### Scenario 1: Single Endpoint Response (Beginner)
**Duration**: 1-2 hours

**Objectives:**
- Detect ransomware infection
- Document initial indicators
- Contain single system
- Assess file-level impact
- Recover using decryption tool
- Complete incident report

**Complexity**: ⭐

### Scenario 2: Incomplete Backup Recovery (Intermediate)
**Duration**: 2-3 hours

**Objectives:**
- Simulate partial backup availability
- Prioritize recovery targets
- Manual file restoration
- Validate data integrity
- Business impact assessment
- Stakeholder communication

**Complexity**: ⭐⭐

### Scenario 3: No Decryption Available (Advanced)
**Duration**: 3-4 hours

**Objectives:**
- Assume no decryption key
- Full system rebuild from scratch
- Data loss assessment
- Alternative recovery methods
- Post-incident hardening
- Comprehensive reporting

**Complexity**: ⭐⭐⭐

### Scenario 4: Time-Pressured Response (Expert)
**Duration**: 1-2 hours (timed)

**Objectives:**
- All previous objectives
- Meet response time SLAs
- Parallel task execution
- Rapid decision-making
- Efficient documentation

**Complexity**: ⭐⭐⭐⭐

---

## 📚 Learning Objectives

By completing this lab, you will be able to:

### Technical Skills

- [ ] Identify ransomware infection indicators
- [ ] Perform system isolation and containment
- [ ] Conduct thorough impact assessments
- [ ] Execute file and system recovery procedures
- [ ] Validate restored system functionality
- [ ] Preserve digital evidence for forensics
- [ ] Use PowerShell for IR tasks
- [ ] Analyze logs and system state

### Process & Documentation

- [ ] Follow structured IR methodology (NIST framework)
- [ ] Create detailed incident timelines
- [ ] Document technical findings clearly
- [ ] Write professional remediation reports
- [ ] Communicate technical info to non-technical stakeholders
- [ ] Develop and test recovery procedures

### Strategic Thinking

- [ ] Prioritize recovery based on business impact
- [ ] Make decisions under pressure
- [ ] Balance speed vs thoroughness
- [ ] Identify process improvement opportunities
- [ ] Recommend preventive measures

---

## 🔄 Detailed Workflow

### Phase 1: Preparation (Before Simulation)

1. **Review Documentation**
   - Read `documentation/incident-response-playbook.md`
   - Understand IR phases
   - Familiarize with tools

2. **Set Up Environment**
   - Fresh VM or restore to baseline
   - Verify all tools working
   - Prepare documentation templates

3. **Generate Test Data**
   ```powershell
   python test-data-generator.py --preset standard
   ```

4. **Create Baseline**
   - Document current system state
   - Take "Pre-Simulation" snapshot
   - Note baseline file count

### Phase 2: Simulation (The "Attack")

5. **Run Simulator**
   ```powershell
   python ransomware-simulator.py
   ```

6. **Observe Behavior**
   - Watch file encryption process
   - Note ransom note creation
   - Document timestamps

### Phase 3: Detection & Analysis

7. **Detect Incident**
   - Discover ransom note
   - Identify encrypted files
   - Check system processes

8. **Initial Analysis**
   - Screenshot evidence
   - Document IoCs
   - Estimate scope

9. **Run Impact Assessment**
   ```powershell
   python impact-analyzer.py
   ```
   - Review automated analysis
   - Identify critical files affected
   - Assess business impact

### Phase 4: Containment

10. **Isolate System**
    - Disconnect network (simulate)
    - Disable user accounts (document)
    - Stop suspicious processes (identify)

11. **Prevent Spread**
    - Check for lateral movement
    - Verify other systems clean
    - Block known IoCs

### Phase 5: Eradication & Recovery

12. **Decision Point**
    - Rebuild vs clean
    - Backup availability
    - Time constraints

13. **Execute Recovery**
    ```powershell
    python decrypt-files.py --key simulation_logs/encryption_key.txt
    ```
    OR
    - Restore from "backup" (snapshot)
    - Rebuild system (practice)

14. **Validate Recovery**
    - Verify all files accessible
    - Check file contents
    - Test functionality

### Phase 6: Post-Incident

15. **Complete Documentation**
    - Fill out remediation report
    - Include all evidence
    - Document lessons learned

16. **Review & Improve**
    - What worked well?
    - What could improve?
    - Update procedures

---

## 🛠 Tools & Scripts

### test-data-generator.py

Creates realistic dummy files for simulation.

```powershell
# Basic usage
python test-data-generator.py

# Options
--output DIR        # Output directory (default: ./test_files)
--preset PRESET     # minimal, standard, or comprehensive
```

**Output**: Documents, spreadsheets, images, JSON files, critical files

### ransomware-simulator.py

Safe encryption simulator for training.

```powershell
# Basic usage (with confirmation prompt)
python ransomware-simulator.py

# Options
--target DIR        # Target directory (default: ./test_files)
--output DIR        # Log output directory
--delay SECONDS     # Delay between encryptions (for realism)
--confirm           # Skip confirmation prompt
```

**Output**: Encrypted files (.encrypted), ransom note, activity log, encryption key

**Safety Features:**
- Only operates in designated directory
- Stores decryption key
- Validates target directory
- Prevents operation in dangerous locations

### impact-analyzer.py

Analyzes incident impact against baseline.

```powershell
# Basic usage
python impact-analyzer.py

# Options
--target DIR        # Directory to analyze
--baseline FILE     # Baseline manifest JSON
```

**Output**: Impact report (JSON), summary (TXT), severity assessment, recommendations

**Analysis Includes:**
- Files encrypted/missing/intact
- Critical file impact
- Encryption percentage
- Severity level
- IR recommendations

### decrypt-files.py

Decrypts files encrypted by simulator.

```powershell
# Basic usage
python decrypt-files.py --key simulation_logs/encryption_key.txt

# Options
--key FILE          # Path to encryption key (required)
--target DIR        # Directory with encrypted files
--validate FILE     # Baseline manifest for validation
```

**Output**: Decrypted files (original names), validation report

---

## 📖 Documentation

### Incident Response Playbook

**Location**: `documentation/incident-response-playbook.md`

**Contents:**
- Complete IR procedures (NIST framework)
- Phase-by-phase checklist
- Containment strategies
- Recovery procedures
- Communication templates
- Metrics and KPIs
- Quick reference guide

**Use**: Primary reference during lab exercises

### Remediation Report Template

**Location**: `documentation/remediation-report-template.md`

**Contents:**
- Executive summary
- Detailed timeline
- Impact assessment
- Containment actions
- Recovery procedures
- Lessons learned
- Recommendations

**Use**: Document your lab findings professionally

---

## ❓ Troubleshooting

### Common Issues

**Issue**: "cryptography module not found"
```powershell
# Solution
pip install cryptography
# Or
pip install -r requirements.txt
```

**Issue**: Simulator says "No target files found"
```powershell
# Solution: Generate test data first
python test-data-generator.py
```

**Issue**: Can't find encryption key
```
# Solution: Key is saved in:
simulation_logs/encryption_key.txt
# Make sure you ran the simulator first
```

**Issue**: Impact analyzer shows no baseline
```
# Solution: Baseline is created by test-data-generator
test_files/BASELINE_MANIFEST.json
# Regenerate test data if missing
```

**Issue**: VM performance is slow
```
# Solutions:
- Increase RAM to 4GB
- Increase CPU cores to 2
- Close other applications on host
- Enable 3D acceleration
```

### Getting Help

1. Check tool help: `python [script].py --help`
2. Review documentation in `documentation/` folder
3. Check VM setup guide troubleshooting section
4. Review Python error messages carefully

---

## 💼 Skills Demonstrated

This lab showcases competencies valuable for security and engineering roles:

### Incident Response
- Systematic IR methodology
- Evidence preservation
- Forensic analysis basics
- Threat containment
- Crisis management

### System Administration
- Windows system management
- Backup and recovery
- System restoration
- Performance monitoring
- Service validation

### Security Operations
- Threat detection and analysis
- Impact assessment
- Vulnerability analysis
- Security hardening
- Risk mitigation

### Technical Documentation
- Incident reporting
- Technical writing
- Process documentation
- Timeline creation
- Executive communication

### Problem Solving
- Analytical thinking
- Decision-making under pressure
- Prioritization
- Troubleshooting
- Root cause analysis

### Tools & Technologies
- Python scripting
- PowerShell
- VirtualBox/Virtualization
- Windows security tools
- Cryptography concepts

---

## 🚧 Future Enhancements

### Potential Expansions

**Multi-System Lab:**
- [ ] Domain controller
- [ ] File server
- [ ] Multiple endpoints
- [ ] Simulated lateral movement

**Advanced Scenarios:**
- [ ] Backup compromise simulation
- [ ] Exfiltration detection
- [ ] Persistence mechanisms
- [ ] Multi-variant ransomware

**Additional Tools:**
- [ ] Network traffic analysis
- [ ] Memory forensics
- [ ] Log aggregation
- [ ] SIEM integration
- [ ] Automated detection

**Certification Alignment:**
- [ ] CompTIA Security+ scenarios
- [ ] CompTIA CySA+ exercises
- [ ] GIAC GCIH practice
- [ ] EC-Council CEH labs

**Automation:**
- [ ] Automated scenario deployment
- [ ] Scripted IR procedures
- [ ] Automated reporting
- [ ] CI/CD for lab updates

---

## 👥 Contributing

This is an educational project, but contributions are welcome!

**Ways to Contribute:**
- Report issues or bugs
- Suggest new scenarios
- Improve documentation
- Add new tools or features
- Share lessons learned

**Guidelines:**
1. Keep focus on defensive/educational use
2. Maintain safety features
3. Document all changes
4. Test thoroughly before submitting

---

## 📄 License

MIT License - See LICENSE file for details

This project is for educational and training purposes only.

---

## ⚠️ Legal & Ethical Disclaimer

**IMPORTANT**: This lab is designed exclusively for:
- Authorized security training
- Personal education and skill development
- Controlled research in isolated environments
- Portfolio demonstration

**PROHIBITED USES:**
- ❌ Running on production systems
- ❌ Unauthorized testing on systems you don't own
- ❌ Creating actual malware
- ❌ Any illegal or unethical purposes

**You are responsible for:**
- Ensuring authorized use only
- Maintaining lab isolation
- Complying with all applicable laws
- Using knowledge gained responsibly

The authors assume no liability for misuse of this educational material.

---

## 🎖 Author

**Engineer Portfolio Project**

Demonstrating:
- Defensive security operations
- Incident response capabilities
- System administration skills
- Technical documentation
- Professional security practices

**Built For**: Engineering and security position applications, demonstrating hands-on IR experience and systematic problem-solving abilities.

---

## 🙏 Acknowledgments

- **NIST Incident Response Framework**: SP 800-61
- **SANS Institute**: Ransomware response resources
- **CISA StopRansomware**: Guidance and best practices
- **cryptography library**: Fernet encryption implementation
- **VirtualBox**: Virtualization platform

---

## 📞 Support & Resources

### Lab-Specific
- Documentation in `documentation/` folder
- VM setup guide in `lab-setup/`
- Tool help: `python [script].py --help`

### External Resources
- CISA Ransomware Guide: https://www.cisa.gov/stopransomware
- NIST IR Guide: https://csrc.nist.gov/publications/detail/sp/800-61/rev-2/final
- No More Ransom: https://www.nomoreransom.org/

### Security Training
- SANS Cyber Aces: https://www.cyberaces.org/
- TryHackMe: https://tryhackme.com/
- HackTheBox: https://www.hackthebox.com/

---

**Get Started**: Follow the [Quick Start](#-quick-start) guide and begin your ransomware response training journey!

**Questions?** Review the documentation or check the troubleshooting section.

**Ready to build your IR skills? Let's begin! 🚀**
