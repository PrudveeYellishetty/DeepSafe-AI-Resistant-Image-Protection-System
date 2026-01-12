#!/bin/bash
# Quick Setup Script for DeepSafe Lightweight Protection v2.0

echo "=========================================="
echo "DeepSafe v2.0 - Quick Setup"
echo "=========================================="
echo ""

# Check Python version
echo "1. Checking Python version..."
python3 --version
if [ $? -ne 0 ]; then
    echo "❌ Python 3 not found. Please install Python 3.10 or later."
    exit 1
fi
echo "✅ Python found"
echo ""

# Create virtual environment
echo "2. Creating virtual environment..."
if [ -d "venv_lightweight" ]; then
    echo "⚠️  Virtual environment already exists. Removing..."
    rm -rf venv_lightweight
fi
python3 -m venv venv_lightweight
echo "✅ Virtual environment created"
echo ""

# Activate virtual environment
echo "3. Activating virtual environment..."
source venv_lightweight/bin/activate
echo "✅ Activated"
echo ""

# Install dependencies
echo "4. Installing dependencies (~50MB)..."
pip install --upgrade pip
pip install -r lightweight_protection/requirements.txt
if [ $? -ne 0 ]; then
    echo "❌ Failed to install dependencies"
    exit 1
fi
echo "✅ Dependencies installed"
echo ""

# Run test
echo "5. Running test..."
python test_lightweight.py
if [ $? -ne 0 ]; then
    echo "❌ Test failed"
    exit 1
fi
echo "✅ Test passed"
echo ""

echo "=========================================="
echo "✅ Setup Complete!"
echo "=========================================="
echo ""
echo "To use DeepSafe:"
echo "  1. Activate environment: source venv_lightweight/bin/activate"
echo "  2. Protect image: python protect_cli.py input.jpg output.jpg --owner 'Your Name'"
echo "  3. See help: python protect_cli.py --help"
echo ""
echo "Test results available in: test_output/"
echo ""
