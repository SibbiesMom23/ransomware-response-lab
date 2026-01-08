#!/usr/bin/env python3
"""
EDUCATIONAL RANSOMWARE SIMULATOR
================================
WARNING: This is for authorized security training ONLY.
Do NOT use on production systems or unauthorized machines.

This simulator safely encrypts test files in a controlled directory
for incident response training purposes.

Features:
- Only operates in designated test directory
- Uses reversible encryption with known key
- Creates ransom note and log files
- Simulates typical ransomware behavior patterns
- Safe for educational labs

Author: IR Training Lab
Purpose: Defensive security education
"""

import os
import sys
import json
import hashlib
import datetime
from pathlib import Path
from cryptography.fernet import Fernet
import argparse


class RansomwareSimulator:
    """Safe ransomware simulator for IR training."""

    def __init__(self, target_dir="./test_files", output_dir="./simulation_logs"):
        """
        Initialize the simulator.

        Args:
            target_dir: Directory containing test files to encrypt
            output_dir: Directory for logs and encryption key
        """
        self.target_dir = Path(target_dir).resolve()
        self.output_dir = Path(output_dir).resolve()
        self.output_dir.mkdir(parents=True, exist_ok=True)

        # Generate encryption key
        self.key = Fernet.generate_key()
        self.cipher = Fernet(self.key)

        # Tracking
        self.encrypted_files = []
        self.start_time = datetime.datetime.now()

        # File extensions to "target" (simulating real ransomware)
        self.target_extensions = [
            '.txt', '.doc', '.docx', '.xls', '.xlsx', '.ppt', '.pptx',
            '.pdf', '.jpg', '.jpeg', '.png', '.zip', '.csv', '.json'
        ]

    def safety_check(self):
        """Verify we're only operating in safe test directory."""
        if not self.target_dir.exists():
            print(f"[ERROR] Target directory does not exist: {self.target_dir}")
            print("[SAFETY] Create test_files directory first and populate with test data")
            return False

        # Check we're not in dangerous locations
        dangerous_paths = [
            Path.home() / "Documents",
            Path.home() / "Desktop",
            Path.home() / "Downloads",
            Path("/"),
            Path("C:\\") if sys.platform == "win32" else None
        ]

        for danger in dangerous_paths:
            if danger and self.target_dir == danger.resolve():
                print(f"[SAFETY ABORT] Cannot operate in: {danger}")
                print("[SAFETY] Only use designated test directories")
                return False

        return True

    def create_ransom_note(self):
        """Create a simulated ransom note."""
        note_content = """
========================================
YOUR FILES HAVE BEEN ENCRYPTED
========================================

** THIS IS A TRAINING SIMULATION **
** NOT REAL RANSOMWARE **

All your important files have been encrypted with military-grade encryption.

What happened to my files?
---------------------------
Your documents, photos, databases and other important files have been encrypted
with the strongest encryption algorithm.

How can I recover my files?
---------------------------
This is a SIMULATION for incident response training.
The decryption key is stored in: simulation_logs/encryption_key.txt

In a real scenario:
- DO NOT pay the ransom
- Isolate the infected system immediately
- Contact your IT/Security team
- Begin incident response procedures

=== TRAINING SCENARIO DETAILS ===
Simulated Encryption Algorithm: Fernet (AES-128)
Timestamp: {timestamp}
Encrypted Files: {count}
Target Directory: {target_dir}

=== REMEDIATION STEPS ===
1. Document the incident
2. Isolate the system (disconnect network)
3. Assess the impact
4. Begin recovery procedures
5. Validate system integrity

========================================
SIMULATION ID: {simulation_id}
========================================
"""

        simulation_id = hashlib.md5(str(self.start_time).encode()).hexdigest()[:8]

        note = note_content.format(
            timestamp=self.start_time.isoformat(),
            count=len(self.encrypted_files),
            target_dir=self.target_dir,
            simulation_id=simulation_id
        )

        # Write ransom note to multiple locations (simulating real behavior)
        note_locations = [
            self.target_dir / "README_RANSOMWARE.txt",
            self.output_dir / "ransom_note.txt"
        ]

        for location in note_locations:
            with open(location, 'w') as f:
                f.write(note)

        print(f"[+] Ransom note created: {note_locations[0]}")

    def encrypt_file(self, file_path):
        """
        Encrypt a single file.

        Args:
            file_path: Path to file to encrypt
        """
        try:
            # Read original file
            with open(file_path, 'rb') as f:
                data = f.read()

            # Encrypt
            encrypted_data = self.cipher.encrypt(data)

            # Write encrypted file with new extension
            encrypted_path = file_path.with_suffix(file_path.suffix + '.encrypted')
            with open(encrypted_path, 'wb') as f:
                f.write(encrypted_data)

            # Remove original (simulating ransomware behavior)
            os.remove(file_path)

            # Track
            self.encrypted_files.append({
                'original': str(file_path),
                'encrypted': str(encrypted_path),
                'timestamp': datetime.datetime.now().isoformat(),
                'size': len(data)
            })

            print(f"[+] Encrypted: {file_path.name}")

        except Exception as e:
            print(f"[!] Failed to encrypt {file_path}: {e}")

    def run_simulation(self, delay=0):
        """
        Run the ransomware simulation.

        Args:
            delay: Seconds to wait between file encryptions (for realism)
        """
        print("\n" + "="*60)
        print("RANSOMWARE SIMULATION - TRAINING MODE")
        print("="*60)
        print(f"Target Directory: {self.target_dir}")
        print(f"Output Directory: {self.output_dir}")
        print("="*60 + "\n")

        # Safety check
        if not self.safety_check():
            print("\n[ABORT] Safety check failed. Simulation terminated.")
            return False

        print("[*] Starting file encryption simulation...")
        print(f"[*] Timestamp: {self.start_time}\n")

        # Find target files
        target_files = []
        for ext in self.target_extensions:
            target_files.extend(self.target_dir.glob(f"*{ext}"))

        if not target_files:
            print("[WARNING] No target files found in test directory")
            print("[HINT] Run test-data-generator.py first to create test files")
            return False

        print(f"[*] Found {len(target_files)} target files\n")

        # Encrypt files
        import time
        for file_path in target_files:
            self.encrypt_file(file_path)
            if delay > 0:
                time.sleep(delay)

        # Create ransom note
        self.create_ransom_note()

        # Save encryption key and log
        self.save_evidence()

        print("\n" + "="*60)
        print("SIMULATION COMPLETE")
        print("="*60)
        print(f"Files Encrypted: {len(self.encrypted_files)}")
        print(f"Encryption Key: {self.output_dir}/encryption_key.txt")
        print(f"Activity Log: {self.output_dir}/encryption_log.json")
        print("="*60 + "\n")

        return True

    def save_evidence(self):
        """Save encryption key and activity log for IR training."""
        # Save encryption key
        key_file = self.output_dir / "encryption_key.txt"
        with open(key_file, 'wb') as f:
            f.write(self.key)
        print(f"[+] Encryption key saved: {key_file}")

        # Save activity log
        log_data = {
            'simulation_id': hashlib.md5(str(self.start_time).encode()).hexdigest()[:8],
            'start_time': self.start_time.isoformat(),
            'end_time': datetime.datetime.now().isoformat(),
            'target_directory': str(self.target_dir),
            'files_encrypted': len(self.encrypted_files),
            'encrypted_files': self.encrypted_files,
            'total_size_bytes': sum(f['size'] for f in self.encrypted_files)
        }

        log_file = self.output_dir / "encryption_log.json"
        with open(log_file, 'w') as f:
            json.dump(log_data, f, indent=2)
        print(f"[+] Activity log saved: {log_file}")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Ransomware Simulator for IR Training",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Run simulation on default test directory
  python ransomware-simulator.py

  # Specify custom directories
  python ransomware-simulator.py --target ./my_test_files --output ./logs

  # Add delay between encryptions (more realistic)
  python ransomware-simulator.py --delay 0.5

WARNING: Only use in authorized training environments!
        """
    )

    parser.add_argument(
        '--target',
        default='./test_files',
        help='Target directory with test files (default: ./test_files)'
    )

    parser.add_argument(
        '--output',
        default='./simulation_logs',
        help='Output directory for logs and key (default: ./simulation_logs)'
    )

    parser.add_argument(
        '--delay',
        type=float,
        default=0,
        help='Delay in seconds between file encryptions (default: 0)'
    )

    parser.add_argument(
        '--confirm',
        action='store_true',
        help='Skip confirmation prompt'
    )

    args = parser.parse_args()

    # Confirmation prompt
    if not args.confirm:
        print("\n" + "!"*60)
        print("WARNING: RANSOMWARE SIMULATION")
        print("!"*60)
        print("This will encrypt files in the target directory.")
        print(f"Target: {args.target}")
        print("\nThis is for TRAINING purposes only!")
        print("Only proceed if this is a test environment.")
        print("!"*60)
        response = input("\nType 'YES' to continue: ")

        if response != 'YES':
            print("\n[ABORT] Simulation cancelled.")
            return

    # Run simulation
    simulator = RansomwareSimulator(
        target_dir=args.target,
        output_dir=args.output
    )

    success = simulator.run_simulation(delay=args.delay)

    if success:
        print("\n[INFO] Next Steps:")
        print("1. Document the incident using documentation templates")
        print("2. Run impact-analyzer.py to assess damage")
        print("3. Follow containment procedures")
        print("4. Use decryption key to practice recovery")

    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
