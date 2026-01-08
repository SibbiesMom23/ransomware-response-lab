#!/usr/bin/env python3
"""
Test Data Generator for Ransomware Lab
======================================
Creates realistic dummy files for ransomware simulation testing.

Generates various file types commonly targeted by ransomware:
- Documents (txt, docx, pdf)
- Spreadsheets (xlsx, csv)
- Images (jpg, png)
- Archives (zip)
- Configuration files (json, xml)

Author: IR Training Lab
"""

import os
import json
import random
import string
from pathlib import Path
from datetime import datetime, timedelta
import argparse


class TestDataGenerator:
    """Generate test files for ransomware simulation."""

    def __init__(self, output_dir="./test_files"):
        """
        Initialize generator.

        Args:
            output_dir: Directory to create test files in
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.files_created = []

    def random_text(self, words=100):
        """Generate random text content."""
        word_list = [
            'project', 'report', 'meeting', 'budget', 'proposal', 'document',
            'analysis', 'data', 'research', 'results', 'summary', 'plan',
            'strategy', 'goals', 'metrics', 'performance', 'review', 'update',
            'status', 'timeline', 'milestone', 'deliverable', 'objective'
        ]

        return ' '.join(random.choices(word_list, k=words))

    def create_text_files(self, count=10):
        """Create text document files."""
        print(f"[*] Creating {count} text files...")

        categories = ['reports', 'notes', 'projects', 'drafts']

        for i in range(count):
            category = random.choice(categories)
            filename = f"{category}_{i+1:03d}.txt"
            filepath = self.output_dir / filename

            content = f"""
=================================
{category.upper()} DOCUMENT
=================================
Document ID: {i+1:04d}
Created: {datetime.now() - timedelta(days=random.randint(1, 365))}
Category: {category}

{self.random_text(random.randint(50, 200))}

---
This is a test file for incident response training.
"""

            with open(filepath, 'w') as f:
                f.write(content)

            self.files_created.append(str(filepath))

        print(f"    Created {count} text files")

    def create_csv_files(self, count=5):
        """Create CSV data files."""
        print(f"[*] Creating {count} CSV files...")

        for i in range(count):
            filename = f"data_export_{i+1:02d}.csv"
            filepath = self.output_dir / filename

            # Generate fake data
            headers = ['ID', 'Name', 'Department', 'Value', 'Status']
            rows = []

            for row_id in range(random.randint(10, 50)):
                rows.append([
                    row_id + 1,
                    f"Item_{row_id+1:03d}",
                    random.choice(['Engineering', 'Finance', 'Operations', 'IT']),
                    random.randint(100, 10000),
                    random.choice(['Active', 'Pending', 'Complete'])
                ])

            with open(filepath, 'w') as f:
                f.write(','.join(headers) + '\n')
                for row in rows:
                    f.write(','.join(str(x) for x in row) + '\n')

            self.files_created.append(str(filepath))

        print(f"    Created {count} CSV files")

    def create_json_files(self, count=5):
        """Create JSON configuration/data files."""
        print(f"[*] Creating {count} JSON files...")

        for i in range(count):
            filename = f"config_{i+1:02d}.json"
            filepath = self.output_dir / filename

            data = {
                'config_id': i + 1,
                'created': str(datetime.now() - timedelta(days=random.randint(1, 180))),
                'settings': {
                    'enabled': random.choice([True, False]),
                    'threshold': random.randint(1, 100),
                    'mode': random.choice(['production', 'development', 'testing'])
                },
                'metadata': {
                    'version': f"{random.randint(1,5)}.{random.randint(0,9)}.{random.randint(0,20)}",
                    'author': f"user_{random.randint(1,50)}",
                    'last_modified': str(datetime.now() - timedelta(hours=random.randint(1, 720)))
                }
            }

            with open(filepath, 'w') as f:
                json.dump(data, f, indent=2)

            self.files_created.append(str(filepath))

        print(f"    Created {count} JSON files")

    def create_dummy_images(self, count=8):
        """Create dummy image placeholder files."""
        print(f"[*] Creating {count} dummy image files...")

        # Create simple placeholder data (not real images, just dummy data)
        for i in range(count):
            ext = random.choice(['.jpg', '.png'])
            filename = f"image_{i+1:03d}{ext}"
            filepath = self.output_dir / filename

            # Write random binary data to simulate image file
            with open(filepath, 'wb') as f:
                # PNG/JPG header simulation
                if ext == '.png':
                    f.write(b'\x89PNG\r\n\x1a\n')  # PNG signature
                else:
                    f.write(b'\xff\xd8\xff\xe0')  # JPEG signature

                # Random data
                f.write(os.urandom(random.randint(1024, 10240)))

            self.files_created.append(str(filepath))

        print(f"    Created {count} image placeholder files")

    def create_office_docs(self, count=8):
        """Create dummy office document files."""
        print(f"[*] Creating {count} office document placeholders...")

        doc_types = [
            ('.docx', 'Document'),
            ('.xlsx', 'Spreadsheet'),
            ('.pptx', 'Presentation'),
            ('.pdf', 'PDF')
        ]

        for i in range(count):
            ext, doc_type = random.choice(doc_types)
            filename = f"{doc_type.lower()}_{i+1:02d}{ext}"
            filepath = self.output_dir / filename

            # Create placeholder with some text content
            content = f"""
[{doc_type.upper()} PLACEHOLDER]

This is a simulated {doc_type} file for incident response training.

Document Properties:
- ID: {i+1:04d}
- Type: {doc_type}
- Created: {datetime.now() - timedelta(days=random.randint(1, 365))}
- Size: Placeholder

In a real scenario, this would be an actual {doc_type} file.
For lab purposes, this placeholder is sufficient to simulate ransomware impact.

{self.random_text(100)}
"""

            with open(filepath, 'w') as f:
                f.write(content)

            self.files_created.append(str(filepath))

        print(f"    Created {count} office document placeholders")

    def create_critical_files(self):
        """Create files that simulate critical business data."""
        print(f"[*] Creating critical business files...")

        critical_files = [
            ('CRITICAL_financial_q4_2024.xlsx', 'Q4 Financial Data'),
            ('CRITICAL_customer_database.csv', 'Customer Database'),
            ('CRITICAL_project_timeline.pptx', 'Project Timeline'),
            ('IMPORTANT_contract_details.docx', 'Contract Information'),
            ('BACKUP_system_config.json', 'System Configuration')
        ]

        for filename, description in critical_files:
            filepath = self.output_dir / filename

            content = f"""
{'='*60}
CRITICAL FILE: {description}
{'='*60}

** This file simulates important business data **

File: {filename}
Description: {description}
Classification: CRITICAL
Last Modified: {datetime.now()}

{self.random_text(150)}

---
For IR Training: This file represents critical business data
that would cause significant impact if encrypted/lost.
{'='*60}
"""

            with open(filepath, 'w') as f:
                f.write(content)

            self.files_created.append(str(filepath))

        print(f"    Created {len(critical_files)} critical files")

    def create_baseline_manifest(self):
        """Create a manifest of all created files for baseline documentation."""
        print(f"[*] Creating baseline manifest...")

        manifest = {
            'created': datetime.now().isoformat(),
            'total_files': len(self.files_created),
            'output_directory': str(self.output_dir),
            'files': []
        }

        for filepath in self.files_created:
            path = Path(filepath)
            manifest['files'].append({
                'name': path.name,
                'path': str(path),
                'size': path.stat().st_size,
                'extension': path.suffix,
                'created': datetime.fromtimestamp(path.stat().st_ctime).isoformat()
            })

        manifest_file = self.output_dir / "BASELINE_MANIFEST.json"
        with open(manifest_file, 'w') as f:
            json.dump(manifest, f, indent=2)

        print(f"    Baseline manifest: {manifest_file}")
        return manifest_file

    def generate_all(self, preset='standard'):
        """
        Generate complete test dataset.

        Args:
            preset: 'minimal', 'standard', or 'comprehensive'
        """
        print("\n" + "="*60)
        print("TEST DATA GENERATOR - IR TRAINING LAB")
        print("="*60)
        print(f"Output Directory: {self.output_dir}")
        print(f"Preset: {preset}")
        print("="*60 + "\n")

        if preset == 'minimal':
            self.create_text_files(5)
            self.create_csv_files(2)
            self.create_json_files(2)
        elif preset == 'standard':
            self.create_text_files(10)
            self.create_csv_files(5)
            self.create_json_files(5)
            self.create_dummy_images(8)
            self.create_office_docs(8)
            self.create_critical_files()
        elif preset == 'comprehensive':
            self.create_text_files(20)
            self.create_csv_files(10)
            self.create_json_files(10)
            self.create_dummy_images(15)
            self.create_office_docs(15)
            self.create_critical_files()

        manifest = self.create_baseline_manifest()

        print("\n" + "="*60)
        print("TEST DATA GENERATION COMPLETE")
        print("="*60)
        print(f"Total Files Created: {len(self.files_created)}")
        print(f"Location: {self.output_dir}")
        print(f"Baseline Manifest: {manifest}")
        print("="*60 + "\n")

        print("[NEXT STEP] Run ransomware-simulator.py to encrypt these files")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Generate test data for ransomware lab",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )

    parser.add_argument(
        '--output',
        default='./test_files',
        help='Output directory for test files (default: ./test_files)'
    )

    parser.add_argument(
        '--preset',
        choices=['minimal', 'standard', 'comprehensive'],
        default='standard',
        help='Dataset size preset (default: standard)'
    )

    args = parser.parse_args()

    generator = TestDataGenerator(output_dir=args.output)
    generator.generate_all(preset=args.preset)


if __name__ == "__main__":
    main()
