#!/bin/bash
# Wordpress-gut installer for macOS/Linux

set -e

echo "=== Wordpress-gut Installer ==="
echo ""

# Check for Python 3
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is required but not found."
    echo "Please install Python 3 from https://www.python.org/downloads/"
    exit 1
fi

echo "Found Python: $(python3 --version)"
echo ""

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv .venv

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "=== Installation complete! ==="
echo ""
echo "Usage:"
echo "  1. Activate the environment:  source .venv/bin/activate"
echo "  2. Paste your HTML into index.html"
echo "  3. Run the script:            python htmlcopy.py"
echo "  4. Paste the cleaned HTML:    Cmd+V (macOS) or Ctrl+V (Linux)"
echo ""
