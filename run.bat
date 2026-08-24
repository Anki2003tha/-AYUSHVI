@echo off
REM Ayushvi - Flask Application Launcher for Windows

echo.
echo ====================================
echo  Ayushvi Plant Health & Mood Tracker
echo ====================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/
    pause
    exit /b 1
)

REM Check if venv exists, if not create it
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
pip install -q -r requirements.txt

REM Initialize database
echo Initializing database...
python -c "from app import init_db; init_db()"

REM Start the application
echo.
echo ====================================
echo  Starting Ayushvi Application
echo ====================================
echo.
echo Opening application at: http://localhost:5000
echo Press Ctrl+C to stop the server
echo.

python app.py

pause
