@echo off
color 0A
echo.
echo ============================================================
echo  MindPulse - Mental Health Assessment Platform
echo ============================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [X] Python is not installed. Please install Python 3.8 or higher.
    pause
    exit /b 1
)

echo [+] Python found
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo [*] Creating virtual environment...
    python -m venv venv
    echo [+] Virtual environment created
) else (
    echo [+] Virtual environment already exists
)

echo.
echo [*] Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo [*] Installing dependencies...
pip install -q -r requirements.txt
echo [+] Dependencies installed

echo.
echo [*] Starting MindPulse application...
echo.
echo ============================================================
echo [+] MindPulse is now running!
echo.
echo [*] Open your browser and visit:
echo     http://localhost:5000
echo.
echo [*] Press Ctrl+C to stop the server
echo ============================================================
echo.

python app.py
pause
