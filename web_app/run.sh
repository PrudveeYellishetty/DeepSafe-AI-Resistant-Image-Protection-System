#!/bin/bash
# Quick start script for DeepSafe Web Application

set -e

echo "========================================="
echo "DeepSafe Web Application Launcher"
echo "========================================="

# Check if we're in the right directory
if [ ! -f "app.py" ]; then
    echo "❌ Error: app.py not found!"
    echo "Please run this script from the web_app directory"
    exit 1
fi

# Check parent venv
if [ ! -d "../venv_lightweight" ]; then
    echo "❌ Error: Virtual environment not found!"
    echo "Please run setup_lightweight.sh in the parent directory first"
    exit 1
fi

echo ""
echo "✓ Activating virtual environment..."
source ../venv_lightweight/bin/activate

echo "✓ Starting Flask server..."
echo ""
echo "========================================="
echo "Server running at: http://localhost:5000"
echo "Press Ctrl+C to stop"
echo "========================================="
echo ""

python app.py
