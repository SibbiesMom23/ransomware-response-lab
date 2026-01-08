# Virtual Machine Setup Guide
## Ransomware Response & Remediation Lab

---

## Overview

This guide will walk you through setting up a safe, isolated virtual machine for conducting ransomware response training. The lab uses VirtualBox to create a controlled environment where you can safely practice incident response procedures.

**Lab Environment:**
- Hypervisor: VirtualBox (free, cross-platform)
- OS: Windows 10/11 (evaluation copy available free)
- Network: Isolated/NAT (no internet access needed for core lab)
- Snapshots: Used for reset/recovery practice

---

## Prerequisites

### Required Software

1. **VirtualBox** (Latest version)
   - Download: https://www.virtualbox.org/wiki/Downloads
   - Install VirtualBox and Extension Pack
   - Supported on: Windows, macOS, Linux

2. **Windows 10/11 ISO**
   - **Option A**: Windows Evaluation (Free for 90 days)
     - Download: https://www.microsoft.com/en-us/evalcenter/
     - Select "Windows 10 Enterprise" or "Windows 11 Enterprise"
   - **Option B**: If you have a Windows license
     - Download from Microsoft: https://www.microsoft.com/software-download/

3. **Python 3.8 or higher**
   - Will be installed on the VM
   - Download: https://www.python.org/downloads/

### System Requirements

**Host Machine (Your Computer):**
- RAM: 8GB minimum (16GB recommended)
- Storage: 40GB free space
- Processor: VT-x/AMD-V capable (virtualization support)

**Virtual Machine Allocation:**
- RAM: 4GB (2GB minimum)
- Storage: 30GB
- CPU: 2 cores

---

## Part 1: VirtualBox Installation

### Windows Host

1. Download VirtualBox installer for Windows
2. Run installer with default options
3. Install Extension Pack (same download page)
4. Reboot if prompted

### macOS Host

1. Download VirtualBox .dmg for macOS
2. Open DMG and run installer
3. Allow kernel extensions in System Preferences > Security
4. Install Extension Pack
5. Reboot if prompted

### Linux Host

```bash
# Ubuntu/Debian
sudo apt update
sudo apt install virtualbox virtualbox-ext-pack

# Fedora
sudo dnf install VirtualBox

# Add your user to vboxusers group
sudo usermod -aG vboxusers $USER
# Log out and back in
```

### Verify Installation

1. Launch VirtualBox
2. Go to File > Preferences > Extensions
3. Verify Extension Pack is installed
4. Check: File > Host Network Manager (should open without error)

---

## Part 2: Create the Virtual Machine

### Step 1: Create New VM

1. Open VirtualBox
2. Click **New**
3. Configure:
   - **Name**: `RansomwareLab-Win10`
   - **Type**: Microsoft Windows
   - **Version**: Windows 10 (64-bit) or Windows 11 (64-bit)
   - Click **Next**

### Step 2: Memory Allocation

- **Recommended**: 4096 MB (4 GB)
- **Minimum**: 2048 MB (2 GB)
- Click **Next**

### Step 3: Hard Disk

- Select **Create a virtual hard disk now**
- Click **Create**

**Hard Disk Settings:**
- **File size**: 30 GB minimum (40 GB recommended)
- **Hard disk file type**: VDI (VirtualBox Disk Image)
- **Storage on physical hard disk**: Dynamically allocated
- Click **Create**

### Step 4: Configure VM Settings

Right-click your new VM > **Settings**

**System:**
- Processor tab:
  - Processors: 2 CPUs
  - Enable: "Enable PAE/NX"

**Display:**
- Video Memory: 128 MB
- Graphics Controller: VBoxSVGA
- Enable: "Enable 3D Acceleration" (optional)

**Storage:**
- Controller: IDE > Empty
- Click CD icon > "Choose a disk file"
- Select your Windows ISO file

**Network:**
- **Adapter 1**:
  - Attached to: **NAT** (allows internet for initial setup)
  - Advanced > Promiscuous Mode: Deny

**Shared Folders** (Optional):
- Add a shared folder to transfer files between host and VM
- Create folder on host: `RansomwareLab-Shared`
- Settings > Shared Folders > Add
  - Folder Path: [Your shared folder]
  - Auto-mount: Yes
  - Access: Full

Click **OK** to save settings

---

## Part 3: Install Windows

### Step 1: Start Installation

1. Select your VM
2. Click **Start**
3. VM will boot from the Windows ISO

### Step 2: Windows Installation Process

1. **Select Language**: English (or your preference)
2. Click **Install Now**
3. **Product Key**:
   - Evaluation: Will be pre-filled or click "I don't have a product key"
   - Licensed: Enter your key
4. **Select Edition**: Windows 10/11 Pro or Enterprise
5. **License Terms**: Accept
6. **Installation Type**: Custom (advanced)
7. **Where to install**:
   - Select the unallocated space
   - Click **Next**

Installation will take 10-15 minutes.

### Step 3: Windows Setup

1. **Region**: Select your region
2. **Keyboard**: Select keyboard layout
3. **Network**:
   - Click "I don't have internet" (bottom left)
   - Continue with limited setup
4. **Account Name**: `LabAdmin` (or your choice)
5. **Password**: Choose a password (remember it!)
6. **Security Questions**: Answer 3 questions
7. **Privacy Settings**: Disable all (this is a lab environment)

Wait for desktop to load.

### Step 4: Install Guest Additions

VirtualBox Guest Additions improve performance and enable features like shared folders.

1. VM Menu: Devices > Insert Guest Additions CD image
2. Windows will prompt to run - click **Run VBoxWindowsAdditions.exe**
3. Follow installer (defaults are fine)
4. **Reboot** when prompted

---

## Part 4: Configure Windows for Lab

### Step 1: Windows Updates (Optional but Recommended)

1. Settings > Update & Security > Windows Update
2. Check for updates
3. Install all updates
4. Reboot if needed

**Note**: For a more realistic "vulnerable" scenario, you could skip updates to simulate an unpatched system.

### Step 2: Disable Windows Defender (Lab Only!)

**WARNING**: Only do this in the isolated lab VM!

```powershell
# Open PowerShell as Administrator
Set-MpPreference -DisableRealtimeMonitoring $true
```

Or via GUI:
1. Windows Security > Virus & threat protection
2. Manage settings > Real-time protection: **Off**
3. Tamper protection: **Off**

### Step 3: Create Lab Directories

Open PowerShell and create:

```powershell
# Create lab structure
mkdir C:\RansomwareLab
cd C:\RansomwareLab

mkdir test_files
mkdir simulation_logs
mkdir incident_reports
```

### Step 4: Install Python

1. Download Python from https://www.python.org/downloads/
2. Run installer
3. **IMPORTANT**: Check "Add Python to PATH"
4. Click "Install Now"
5. Verify installation:
   ```powershell
   python --version
   ```

### Step 5: Install Lab Dependencies

```powershell
# Install cryptography library
pip install cryptography
```

### Step 6: Transfer Lab Files to VM

**Option A: Shared Folder**
- Copy files from host's shared folder to `C:\RansomwareLab`

**Option B: Download from GitHub**
```powershell
# If you've pushed to GitHub
# Install git first: https://git-scm.com/download/win
git clone https://github.com/[YourUsername]/ransomware-response-lab.git C:\RansomwareLab
```

**Option C: Manual Transfer**
- Download lab files on host
- Drag and drop into VM window (if Guest Additions installed)

---

## Part 5: Network Isolation (Important!)

For realistic training, isolate the VM to prevent accidental spread.

### Method 1: Disconnect Network (Recommended for Simulation)

1. VM Settings > Network > Adapter 1
2. Change "Attached to" from NAT to **Not attached**
3. Click OK

**Result**: VM has no network access - completely isolated

### Method 2: Internal Network (For Multi-VM Labs)

1. VM Settings > Network > Adapter 1
2. Change "Attached to" to **Internal Network**
3. Name: `RansomwareLab`

**Result**: VMs can talk to each other but not external network

### Method 3: Keep NAT (If You Need Internet Access)

- Keep NAT if you need to download additional tools
- Just be careful when running simulations

---

## Part 6: Create Snapshots

Snapshots let you save VM state and restore instantly. Essential for lab training!

### Create Pre-Infection Baseline Snapshot

1. Ensure VM is in clean state (before any simulation)
2. VM > Machine > Take Snapshot
3. Name: `01-Clean-Baseline`
4. Description: "Fresh Windows install, lab tools installed, ready for simulation"
5. Click **OK**

### Create Additional Snapshots

Recommended snapshots:

1. **02-Pre-Simulation**
   - After generating test files
   - Before running ransomware simulator

2. **03-Post-Infection**
   - After running simulator
   - Before starting containment
   - Good for practicing detection repeatedly

3. **04-Post-Containment**
   - After containment steps
   - Before recovery

### Restoring Snapshots

1. Right-click VM > Snapshots
2. Select desired snapshot
3. Click **Restore**
4. Confirm (this will save current state as a new snapshot)

---

## Part 7: Lab Validation

### Pre-Flight Checklist

Verify your lab is ready:

- [ ] VirtualBox installed and working
- [ ] Windows VM created and running
- [ ] Guest Additions installed
- [ ] Python 3.8+ installed and in PATH
- [ ] Lab files copied to VM
- [ ] `cryptography` library installed
- [ ] Network isolated (or understood)
- [ ] Baseline snapshot created
- [ ] Windows Defender disabled (lab only!)

### Test Lab Components

**Test 1: Python and Dependencies**
```powershell
cd C:\RansomwareLab\simulation
python --version
python -c "from cryptography.fernet import Fernet; print('Cryptography OK')"
```

**Test 2: Generate Test Data**
```powershell
cd C:\RansomwareLab\simulation
python test-data-generator.py --preset minimal
```

Verify: Files created in `test_files\` directory

**Test 3: Snapshot Restore**
1. Make a change (create a file, modify desktop)
2. Restore to baseline snapshot
3. Verify change is reverted

---

## Part 8: Lab Usage Workflow

### Typical Lab Session

1. **Start Clean**
   - Restore to baseline snapshot
   - Or start VM fresh

2. **Generate Test Data**
   ```powershell
   python simulation\test-data-generator.py
   ```

3. **Create Pre-Simulation Snapshot**
   - Name: `Pre-Sim-[Date]`

4. **Run Simulation**
   ```powershell
   python simulation\ransomware-simulator.py
   ```

5. **Practice IR**
   - Detect the "incident"
   - Follow IR playbook
   - Document actions
   - Run impact assessment
   - Execute recovery

6. **Clean Up**
   - Either restore snapshot
   - Or manually clean for practice

7. **Repeat**
   - Try different scenarios
   - Practice different response paths

---

## Troubleshooting

### VM Won't Start

**Error**: "VT-x is not available"
- **Solution**: Enable virtualization in BIOS
  - Reboot host machine
  - Enter BIOS (usually F2, F12, or Del during boot)
  - Find "Virtualization Technology" or "VT-x"
  - Enable it
  - Save and reboot

### VM is Slow

- Increase RAM allocation (4GB recommended)
- Increase CPU cores to 2
- Close other applications on host
- Enable 3D acceleration in Display settings

### Guest Additions Won't Install

- Ensure Windows is fully updated
- Run installer as Administrator
- Disable antivirus temporarily
- Reboot and try again

### Shared Folder Not Visible

- Verify Guest Additions installed
- Check VM Settings > Shared Folders
- In Windows VM: Open File Explorer > Network > VBOXSVR

### Python Not Found

- Reinstall Python with "Add to PATH" checked
- Or manually add: `C:\Users\[User]\AppData\Local\Programs\Python\Python3x\`

### Cryptography Won't Install

```powershell
# Upgrade pip first
python -m pip install --upgrade pip

# Then try again
pip install cryptography
```

---

## Security Notes

### Lab Safety Rules

1. **NEVER run simulations on production systems**
2. **ALWAYS use isolated VM**
3. **NEVER connect to corporate networks during simulation**
4. **Keep lab files separate from important data**
5. **Understand what each script does before running**

### Cleanup After Lab

When finished with training:

1. Delete any sensitive data created in lab
2. Delete VM if no longer needed
3. Or keep isolated for future training

### Host Protection

- Keep host OS antivirus enabled
- Don't share folders with important data
- Regular backups of host system

---

## Advanced Configurations

### Multi-VM Lab (Future Enhancement)

Create additional VMs for more realistic scenarios:

1. **Domain Controller VM**
   - Windows Server evaluation
   - Simulates enterprise environment

2. **File Server VM**
   - Shared file storage
   - Target for lateral movement

3. **Analyst Workstation**
   - Clean system for IR work
   - Forensic tool installation

All VMs on same Internal Network for communication.

### Automated Snapshots

Create VirtualBox scripts to automate snapshot management:

```bash
#!/bin/bash
# Take snapshot with timestamp
VBoxManage snapshot "RansomwareLab-Win10" take "Auto-$(date +%Y%m%d_%H%M%S)"
```

---

## Resources

### VirtualBox Documentation
- User Manual: https://www.virtualbox.org/manual/
- Forums: https://forums.virtualbox.org/

### Windows Evaluation Downloads
- Windows 10: https://www.microsoft.com/en-us/evalcenter/evaluate-windows-10-enterprise
- Windows 11: https://www.microsoft.com/en-us/evalcenter/evaluate-windows-11-enterprise
- Windows Server: https://www.microsoft.com/en-us/evalcenter/evaluate-windows-server-2022

### Additional Tools (Optional)

**Forensic Tools:**
- Sysinternals Suite: https://docs.microsoft.com/sysinternals/
- Process Hacker: https://processhacker.sourceforge.io/
- Wireshark: https://www.wireshark.org/

**Security Tools:**
- ClamAV (open-source AV): https://www.clamav.net/
- YARA: https://virustotal.github.io/yara/

---

## Next Steps

Once your VM is set up and validated:

1. Read the **Incident Response Playbook** (`documentation/incident-response-playbook.md`)
2. Review the **Remediation Report Template** (`documentation/remediation-report-template.md`)
3. Run through a complete scenario following the lab README
4. Document your findings and practice
5. Repeat with different scenarios and approaches

---

## Support

Having issues? Check:

1. This guide's Troubleshooting section
2. Lab README.md for common issues
3. VirtualBox forums
4. Python/cryptography documentation

**Lab-Specific Questions:**
- Review lab documentation in `documentation/` folder
- Check tool help: `python [script.py] --help`

---

**Document Version**: 1.0
**Last Updated**: 2024
**Lab Environment**: VirtualBox + Windows 10/11
