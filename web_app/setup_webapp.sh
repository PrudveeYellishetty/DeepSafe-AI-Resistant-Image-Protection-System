#!/bin/bash
# Setup Flask Web Application
# This script installs dependencies and runs the DeepSafe web interface

set -e

echo "========================================="
echo "DeepSafe Flask Web Application Setup"
echo "========================================="

# Check if parent venv exists
if [ ! -d "../venv_lightweight" ]; then
    echo "❌ Parent virtual environment not found!"
    echo "Please run ./setup_lightweight.sh first"
    exit 1
fi

echo ""
echo "✓ Using existing virtual environment"

# Activate parent venv
source ../venv_lightweight/bin/activate

# Install Flask dependencies
echo ""
echo "Installing Flask dependencies..."
pip install flask flask-cors werkzeug --quiet

echo ""
echo "========================================="
echo "Setup Complete!"
echo "========================================="
echo ""
echo "To start the web server:"
echo "  1. Activate the environment:"
echo "     source ../venv_lightweight/bin/activate"
echo ""
echo "  2. Run the application:"
echo "     python app.py"
echo ""
echo "  3. Open browser:"
echo "     http://localhost:5000"
echo ""
echo "========================================="
