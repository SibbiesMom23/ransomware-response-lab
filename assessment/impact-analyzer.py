#!/usr/bin/env python3
"""
Ransomware Impact Assessment Tool
=================================
Analyzes the impact of a ransomware incident by comparing
current system state against baseline.

Assesses:
- File encryption/modification
- Data availability
- System accessibility
- Critical file impact
- Overall damage scope

Author: IR Training Lab
"""

import os
import json
import hashlib
from pathlib import Path
from datetime import datetime
import argparse


class ImpactAnalyzer:
    """Analyze ransomware impact on the system."""

    def __init__(self, target_dir="./test_files", baseline_file=None):
        """
        Initialize impact analyzer.

        Args:
            target_dir: Directory to analyze
            baseline_file: Path to baseline manifest JSON
        """
        self.target_dir = Path(target_dir)
        self.baseline = None
        self.current_state = {}
        self.impact_report = {}

        if baseline_file:
            self.load_baseline(baseline_file)

    def load_baseline(self, baseline_file):
        """Load baseline manifest for comparison."""
        baseline_path = Path(baseline_file)

        if not baseline_path.exists():
            print(f"[WARNING] Baseline file not found: {baseline_file}")
            return False

        with open(baseline_path, 'r') as f:
            self.baseline = json.load(f)

        print(f"[+] Loaded baseline: {len(self.baseline.get('files', []))} files")
        return True

    def scan_current_state(self):
        """Scan current directory state."""
        print(f"[*] Scanning current state: {self.target_dir}")

        if not self.target_dir.exists():
            print(f"[ERROR] Target directory does not exist: {self.target_dir}")
            return False

        files = []
        for item in self.target_dir.iterdir():
            if item.is_file():
                files.append({
                    'name': item.name,
                    'path': str(item),
                    'size': item.stat().st_size,
                    'extension': item.suffix,
                    'modified': datetime.fromtimestamp(item.stat().st_mtime).isoformat()
                })

        self.current_state = {
            'scanned': datetime.now().isoformat(),
            'total_files': len(files),
            'directory': str(self.target_dir),
            'files': files
        }

        print(f"[+] Current state: {len(files)} files found")
        return True

    def compare_states(self):
        """Compare baseline vs current state."""
        print("[*] Performing impact analysis...")

        if not self.baseline:
            print("[ERROR] No baseline loaded for comparison")
            return None

        baseline_files = {f['name']: f for f in self.baseline.get('files', [])}
        current_files = {f['name']: f for f in self.current_state.get('files', [])}

        analysis = {
            'missing_files': [],
            'encrypted_files': [],
            'new_files': [],
            'modified_files': [],
            'intact_files': [],
            'critical_impact': []
        }

        # Check for missing/encrypted files
        for name, baseline_file in baseline_files.items():
            if name not in current_files:
                # Check if encrypted version exists
                encrypted_name = name + '.encrypted'
                if encrypted_name in current_files:
                    analysis['encrypted_files'].append({
                        'original': name,
                        'encrypted': encrypted_name,
                        'baseline_size': baseline_file['size'],
                        'encrypted_size': current_files[encrypted_name]['size']
                    })

                    # Check if critical
                    if 'CRITICAL' in name or 'IMPORTANT' in name:
                        analysis['critical_impact'].append(name)
                else:
                    analysis['missing_files'].append(name)
            else:
                # File exists - check if modified
                current_file = current_files[name]
                if current_file['size'] != baseline_file['size']:
                    analysis['modified_files'].append(name)
                else:
                    analysis['intact_files'].append(name)

        # Check for new files (ransom notes, etc.)
        for name in current_files:
            if name not in baseline_files and not name.endswith('.encrypted'):
                analysis['new_files'].append(name)

        return analysis

    def calculate_metrics(self, analysis):
        """Calculate impact metrics."""
        total_baseline = len(self.baseline.get('files', []))

        metrics = {
            'total_files_baseline': total_baseline,
            'total_files_current': self.current_state['total_files'],
            'files_encrypted': len(analysis['encrypted_files']),
            'files_missing': len(analysis['missing_files']),
            'files_intact': len(analysis['intact_files']),
            'new_files': len(analysis['new_files']),
            'critical_files_affected': len(analysis['critical_impact']),
            'encryption_rate': round((len(analysis['encrypted_files']) / total_baseline * 100), 2) if total_baseline > 0 else 0,
            'data_loss_rate': round(((len(analysis['missing_files']) + len(analysis['encrypted_files'])) / total_baseline * 100), 2) if total_baseline > 0 else 0
        }

        return metrics

    def generate_severity_assessment(self, metrics):
        """Determine incident severity."""
        encryption_rate = metrics['encryption_rate']
        critical_affected = metrics['critical_files_affected']

        if encryption_rate >= 75 or critical_affected >= 3:
            severity = "CRITICAL"
            impact = "Massive data loss, business operations severely impacted"
        elif encryption_rate >= 50 or critical_affected >= 2:
            severity = "HIGH"
            impact = "Significant data loss, major business disruption"
        elif encryption_rate >= 25 or critical_affected >= 1:
            severity = "MEDIUM"
            impact = "Moderate data loss, some business functions affected"
        else:
            severity = "LOW"
            impact = "Limited data loss, minimal business impact"

        return {
            'severity': severity,
            'impact_description': impact,
            'encryption_rate': encryption_rate,
            'critical_files_affected': critical_affected
        }

    def generate_recommendations(self, severity_level):
        """Generate IR recommendations based on severity."""
        recommendations = {
            'immediate_actions': [],
            'containment_steps': [],
            'recovery_priorities': []
        }

        # Immediate actions (always apply)
        recommendations['immediate_actions'] = [
            "Disconnect affected system from network immediately",
            "Do NOT pay ransom or contact attackers",
            "Preserve all evidence (logs, ransom note, encrypted files)",
            "Notify IT/Security team and management",
            "Document current system state with screenshots"
        ]

        # Containment based on severity
        if severity_level in ['CRITICAL', 'HIGH']:
            recommendations['containment_steps'] = [
                "Isolate entire network segment",
                "Disable all user accounts except IR team",
                "Block all outbound traffic",
                "Scan all connected systems for IoCs",
                "Check domain controller for compromise",
                "Review recent authentication logs"
            ]
        else:
            recommendations['containment_steps'] = [
                "Isolate affected endpoint",
                "Disable user account",
                "Check immediate network neighbors",
                "Review local authentication logs"
            ]

        # Recovery priorities
        if severity_level == 'CRITICAL':
            recommendations['recovery_priorities'] = [
                "Restore critical business files from backup FIRST",
                "Rebuild system from clean image",
                "Validate backup integrity before restoration",
                "Implement enhanced monitoring",
                "Review and update backup strategy"
            ]
        else:
            recommendations['recovery_priorities'] = [
                "Attempt file recovery from shadow copies",
                "Restore from backups if available",
                "Rebuild system if necessary",
                "Validate restored files"
            ]

        return recommendations

    def analyze(self, generate_report=True):
        """Run complete impact analysis."""
        print("\n" + "="*70)
        print("RANSOMWARE IMPACT ASSESSMENT")
        print("="*70 + "\n")

        # Scan current state
        if not self.scan_current_state():
            return None

        # Compare against baseline
        analysis = self.compare_states()
        if not analysis:
            print("[ERROR] Analysis failed")
            return None

        # Calculate metrics
        metrics = self.calculate_metrics(analysis)

        # Assess severity
        severity = self.generate_severity_assessment(metrics)

        # Generate recommendations
        recommendations = self.generate_recommendations(severity['severity'])

        # Compile full report
        report = {
            'assessment_timestamp': datetime.now().isoformat(),
            'target_directory': str(self.target_dir),
            'analysis': analysis,
            'metrics': metrics,
            'severity': severity,
            'recommendations': recommendations
        }

        self.impact_report = report

        # Display summary
        self.print_summary(report)

        # Save report
        if generate_report:
            self.save_report(report)

        return report

    def print_summary(self, report):
        """Print impact assessment summary."""
        metrics = report['metrics']
        severity = report['severity']

        print("="*70)
        print("IMPACT SUMMARY")
        print("="*70)
        print(f"Severity Level: {severity['severity']}")
        print(f"Impact: {severity['impact_description']}")
        print()
        print(f"Files Encrypted: {metrics['files_encrypted']} ({metrics['encryption_rate']}%)")
        print(f"Files Missing: {metrics['files_missing']}")
        print(f"Files Intact: {metrics['files_intact']}")
        print(f"Critical Files Affected: {metrics['critical_files_affected']}")
        print(f"Data Loss Rate: {metrics['data_loss_rate']}%")
        print()

        print("="*70)
        print("IMMEDIATE ACTIONS REQUIRED")
        print("="*70)
        for i, action in enumerate(report['recommendations']['immediate_actions'], 1):
            print(f"{i}. {action}")
        print()

        print("="*70)
        print("CONTAINMENT STEPS")
        print("="*70)
        for i, step in enumerate(report['recommendations']['containment_steps'], 1):
            print(f"{i}. {step}")
        print()

    def save_report(self, report):
        """Save impact report to file."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_file = Path(f"impact_assessment_{timestamp}.json")

        with open(report_file, 'w') as f:
            json.dump(report, f, indent=2)

        print(f"[+] Full report saved: {report_file}")

        # Also create a human-readable summary
        summary_file = Path(f"impact_summary_{timestamp}.txt")
        with open(summary_file, 'w') as f:
            f.write("="*70 + "\n")
            f.write("RANSOMWARE IMPACT ASSESSMENT SUMMARY\n")
            f.write("="*70 + "\n\n")
            f.write(f"Assessment Time: {report['assessment_timestamp']}\n")
            f.write(f"Target Directory: {report['target_directory']}\n\n")

            f.write(f"SEVERITY: {report['severity']['severity']}\n")
            f.write(f"Impact: {report['severity']['impact_description']}\n\n")

            f.write("METRICS:\n")
            for key, value in report['metrics'].items():
                f.write(f"  {key}: {value}\n")

            f.write("\nIMMEDIATE ACTIONS:\n")
            for action in report['recommendations']['immediate_actions']:
                f.write(f"  - {action}\n")

        print(f"[+] Summary saved: {summary_file}")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Analyze ransomware impact",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )

    parser.add_argument(
        '--target',
        default='./test_files',
        help='Directory to analyze (default: ./test_files)'
    )

    parser.add_argument(
        '--baseline',
        default='./test_files/BASELINE_MANIFEST.json',
        help='Baseline manifest file'
    )

    args = parser.parse_args()

    analyzer = ImpactAnalyzer(
        target_dir=args.target,
        baseline_file=args.baseline
    )

    analyzer.analyze()


if __name__ == "__main__":
    main()
