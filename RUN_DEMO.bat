@echo off
REM ============================================================
REM PDF AUTOMATION DEMO - Windows Batch File
REM ============================================================
REM Double-click this file to run the demo!

echo.
echo ============================================================
echo  PDF AUTOMATION SYSTEM - WINDOWS DEMO
echo ============================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo.
    echo To fix:
    echo 1. Go to https://www.python.org/downloads/
    echo 2. Download Python 3.11 or 3.12
    echo 3. Run installer
    echo 4. CHECK: "Add Python to PATH"
    echo 5. Restart Command Prompt
    echo 6. Try again
    echo.
    pause
    exit /b 1
)

echo ✓ Python found!
echo.

REM Check if required packages are installed
echo Installing required packages...
pip install pypdf reportlab --quiet

echo.
echo Running demo...
echo.

REM Run the Python script
python fill_pdfs.py

echo.
pause
