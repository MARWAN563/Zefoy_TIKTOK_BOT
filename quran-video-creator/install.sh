#!/bin/bash
# Quran Video Creator - Linux/macOS Installation Script
# سكريبت التثبيت لأنظمة Linux/macOS

set -e

echo "========================================"
echo "Quran Video Creator - Installation"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8+ first"
    exit 1
fi

echo "[1/6] Checking Python version..."
python3 --version

echo "[2/6] Creating virtual environment..."
python3 -m venv venv

echo "[3/6] Activating virtual environment..."
source venv/bin/activate

echo "[4/6] Upgrading pip..."
pip install --upgrade pip

echo "[5/6] Installing requirements..."
pip install -r requirements.txt

echo "[6/6] Creating .env file..."
if [ ! -f .env ]; then
    cp .env.example .env
    echo ".env file created. Please edit it and add your Pexels API key."
else
    echo ".env file already exists."
fi

echo ""
echo "========================================"
echo "Installation completed successfully!"
echo "========================================"
echo ""
echo "Next steps:"
echo "1. Edit .env file and add your Pexels API key"
echo "2. Install FFmpeg if not already installed:"
echo "   - Ubuntu/Debian: sudo apt-get install ffmpeg"
echo "   - macOS: brew install ffmpeg"
echo "3. Run: python main.py check"
echo "4. Run: python main.py examples"
echo ""
echo "To activate the virtual environment in the future:"
echo "   source venv/bin/activate"
echo ""
