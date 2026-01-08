#!/usr/bin/env python3
"""
File Decryption Tool for Ransomware Lab
=======================================
Decrypts files encrypted by the ransomware simulator using the
stored encryption key.

WARNING: Only use on files encrypted by the simulator!

Author: IR Training Lab
"""

import os
import json
from pathlib import Path
from cryptography.fernet import Fernet
import argparse


class FileDecryptor:
    """Decrypt files from ransomware simulation."""

    def __init__(self, key_file, target_dir="./test_files"):
        """
        Initialize decryptor.

        Args:
            key_file: Path to encryption key file
            target_dir: Directory containing encrypted files
        """
        self.key_file = Path(key_file)
        self.target_dir = Path(target_dir)
        self.key = None
        self.cipher = None
        self.decrypted_files = []

    def load_key(self):
        """Load encryption key from file."""
        if not self.key_file.exists():
            print(f"[ERROR] Key file not found: {self.key_file}")
            return False

        try:
            with open(self.key_file, 'rb') as f:
                self.key = f.read()

            self.cipher = Fernet(self.key)
            print(f"[+] Encryption key loaded from {self.key_file}")
            return True

        except Exception as e:
            print(f"[ERROR] Failed to load key: {e}")
            return False

    def decrypt_file(self, encrypted_file):
        """
        Decrypt a single file.

        Args:
            encrypted_file: Path to encrypted file
        """
        try:
            # Read encrypted data
            with open(encrypted_file, 'rb') as f:
                encrypted_data = f.read()

            # Decrypt
            decrypted_data = self.cipher.decrypt(encrypted_data)

            # Determine original filename (remove .encrypted extension)
            if encrypted_file.suffix == '.encrypted':
                original_file = encrypted_file.with_suffix('')
            else:
                original_file = encrypted_file.with_name(encrypted_file.stem + '_decrypted' + encrypted_file.suffix)

            # Write decrypted file
            with open(original_file, 'wb') as f:
                f.write(decrypted_data)

            # Remove encrypted file
            os.remove(encrypted_file)

            self.decrypted_files.append({
                'encrypted': str(encrypted_file),
                'decrypted': str(original_file),
                'size': len(decrypted_data)
            })

            print(f"[+] Decrypted: {encrypted_file.name} -> {original_file.name}")
            return True

        except Exception as e:
            print(f"[!] Failed to decrypt {encrypted_file.name}: {e}")
            return False

    def decrypt_all(self):
        """Decrypt all .encrypted files in target directory."""
        print("\n" + "="*60)
        print("FILE DECRYPTION TOOL")
        print("="*60)
        print(f"Target Directory: {self.target_dir}")
        print("="*60 + "\n")

        # Load key
        if not self.load_key():
            print("\n[ABORT] Cannot proceed without encryption key")
            return False

        # Find encrypted files
        encrypted_files = list(self.target_dir.glob("*.encrypted"))

        if not encrypted_files:
            print("[WARNING] No encrypted files found in target directory")
            return False

        print(f"[*] Found {len(encrypted_files)} encrypted files\n")

        # Decrypt each file
        success_count = 0
        for file_path in encrypted_files:
            if self.decrypt_file(file_path):
                success_count += 1

        # Summary
        print("\n" + "="*60)
        print("DECRYPTION COMPLETE")
        print("="*60)
        print(f"Files Decrypted: {success_count}/{len(encrypted_files)}")
        print(f"Failed: {len(encrypted_files) - success_count}")
        print("="*60 + "\n")

        return True

    def validate_recovery(self, baseline_file=None):
        """
        Validate file recovery against baseline.

        Args:
            baseline_file: Path to baseline manifest
        """
        if not baseline_file or not Path(baseline_file).exists():
            print("[INFO] No baseline provided for validation")
            return

        print("[*] Validating recovery against baseline...")

        with open(baseline_file, 'r') as f:
            baseline = json.load(f)

        baseline_files = {f['name']: f for f in baseline.get('files', [])}
        current_files = {f.name: f for f in self.target_dir.iterdir() if f.is_file()}

        recovered = 0
        missing = 0

        for name in baseline_files:
            if name in current_files:
                recovered += 1
            else:
                missing += 1
                print(f"[!] Still missing: {name}")

        print(f"\n[+] Recovery Validation:")
        print(f"    Files Recovered: {recovered}/{len(baseline_files)}")
        print(f"    Files Missing: {missing}")

        if missing == 0:
            print(f"    Status: COMPLETE ✓")
        else:
            print(f"    Status: PARTIAL")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Decrypt files from ransomware simulation",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Decrypt files using key from simulation logs
  python decrypt-files.py --key ./simulation_logs/encryption_key.txt

  # Decrypt and validate against baseline
  python decrypt-files.py --key ./simulation_logs/encryption_key.txt --validate ./test_files/BASELINE_MANIFEST.json

  # Specify custom target directory
  python decrypt-files.py --key ./logs/encryption_key.txt --target ./my_files
        """
    )

    parser.add_argument(
        '--key',
        required=True,
        help='Path to encryption key file'
    )

    parser.add_argument(
        '--target',
        default='./test_files',
        help='Directory containing encrypted files (default: ./test_files)'
    )

    parser.add_argument(
        '--validate',
        help='Baseline manifest file for validation (optional)'
    )

    args = parser.parse_args()

    # Run decryption
    decryptor = FileDecryptor(
        key_file=args.key,
        target_dir=args.target
    )

    success = decryptor.decrypt_all()

    # Validate if baseline provided
    if success and args.validate:
        decryptor.validate_recovery(args.validate)

    if success:
        print("\n[INFO] Recovery Steps:")
        print("1. Verify all files are accessible")
        print("2. Check file contents for corruption")
        print("3. Test application functionality")
        print("4. Document recovery in remediation report")
        print("5. Clean ransom notes from system")


if __name__ == "__main__":
    main()
