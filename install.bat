@echo off
REM Wordpress-gut installer for Windows

echo === Wordpress-gut Installer ===
echo.

REM Check for Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python is required but not found.
    echo Please install Python from https://www.python.org/downloads/
    pause
    exit /b 1
)

echo Found Python:
python --version
echo.

REM Create virtual environment
echo Creating virtual environment...
python -m venv .venv

REM Activate virtual environment
echo Activating virtual environment...
call .venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

echo.
echo === Installation complete! ===
echo.
echo Usage:
echo   1. Activate the environment:  .venv\Scripts\activate
echo   2. Paste your HTML into index.html
echo   3. Run the script:            python htmlcopy.py
echo   4. Paste the cleaned HTML:    Ctrl+V
echo.
pause
