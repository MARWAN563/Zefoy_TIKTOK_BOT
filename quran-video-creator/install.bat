@echo off
REM Quran Video Creator - Windows Installation Script
REM سكريبت التثبيت لنظام Windows

echo ========================================
echo Quran Video Creator - Installation
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

echo [1/5] Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo ERROR: Failed to create virtual environment
    pause
    exit /b 1
)

echo [2/5] Activating virtual environment...
call venv\Scripts\activate.bat

echo [3/5] Upgrading pip...
python -m pip install --upgrade pip

echo [4/5] Installing requirements...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install requirements
    pause
    exit /b 1
)

echo [5/5] Creating .env file...
if not exist .env (
    copy .env.example .env
    echo .env file created. Please edit it and add your Pexels API key.
) else (
    echo .env file already exists.
)

echo.
echo ========================================
echo Installation completed successfully!
echo ========================================
echo.
echo Next steps:
echo 1. Edit .env file and add your Pexels API key
echo 2. Install FFmpeg if not already installed
echo 3. Run: python main.py check
echo 4. Run: python main.py examples
echo.
echo To activate the virtual environment in the future:
echo   venv\Scripts\activate
echo.

pause
