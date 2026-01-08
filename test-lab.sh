#!/bin/bash
# Quick Lab Validation Script
# Tests that all components are present and Python scripts are valid

echo "=============================================="
echo "Ransomware Response Lab - Validation Test"
echo "=============================================="
echo ""

# Check Python version
echo "[*] Checking Python version..."
python3 --version || { echo "[!] Python 3 not found"; exit 1; }
echo ""

# Check directory structure
echo "[*] Checking directory structure..."
dirs=("simulation" "assessment" "recovery" "documentation" "lab-setup")
for dir in "${dirs[@]}"; do
    if [ -d "$dir" ]; then
        echo "  ✓ $dir/"
    else
        echo "  ✗ $dir/ (MISSING)"
    fi
done
echo ""

# Check Python scripts
echo "[*] Checking Python scripts..."
scripts=(
    "simulation/ransomware-simulator.py"
    "simulation/test-data-generator.py"
    "assessment/impact-analyzer.py"
    "recovery/decrypt-files.py"
)

for script in "${scripts[@]}"; do
    if [ -f "$script" ]; then
        echo "  ✓ $script"
        # Try importing to check syntax
        python3 -m py_compile "$script" 2>/dev/null
        if [ $? -eq 0 ]; then
            echo "    └─ Syntax OK"
        else
            echo "    └─ Syntax ERROR"
        fi
    else
        echo "  ✗ $script (MISSING)"
    fi
done
echo ""

# Check documentation
echo "[*] Checking documentation..."
docs=(
    "README.md"
    "documentation/incident-response-playbook.md"
    "documentation/remediation-report-template.md"
    "lab-setup/vm-setup-guide.md"
)

for doc in "${docs[@]}"; do
    if [ -f "$doc" ]; then
        echo "  ✓ $doc"
    else
        echo "  ✗ $doc (MISSING)"
    fi
done
echo ""

# Check dependencies
echo "[*] Checking Python dependencies..."
if [ -f "requirements.txt" ]; then
    echo "  ✓ requirements.txt found"
    cat requirements.txt
else
    echo "  ✗ requirements.txt (MISSING)"
fi
echo ""

echo "=============================================="
echo "Validation Complete!"
echo "=============================================="
echo ""
echo "Next Steps:"
echo "1. Install dependencies: pip3 install -r requirements.txt"
echo "2. Read the README.md for full lab instructions"
echo "3. Follow lab-setup/vm-setup-guide.md to create VM"
echo "4. Run your first simulation!"
echo ""
