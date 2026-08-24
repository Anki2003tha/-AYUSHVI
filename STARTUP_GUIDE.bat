@echo off
REM ===================================================
REM  Ayushvi - Complete Setup & Training Guide
REM ===================================================
REM This file shows all the steps to get Ayushvi running

echo.
echo ===================================================
echo  🌿 AYUSHVI - COMPLETE SETUP INSTRUCTIONS
echo ===================================================
echo.
echo Step 1: Install Python from https://www.python.org/
echo Step 2: Add Python to PATH during installation
echo Step 3: Open Command Prompt in project folder
echo.
echo Then run these commands in order:
echo.
echo === OPTION A: AUTOMATIC (Recommended) ===
echo 1. Double-click: run.bat
echo 2. Wait for installation
echo 3. In NEW terminal: python train_model.py
echo 4. Wait for training to complete (20-120 minutes)
echo 5. Open http://localhost:5000
echo.
echo === OPTION B: MANUAL SETUP ===
echo.
echo Step 1: Create Virtual Environment
echo   python -m venv venv
echo.
echo Step 2: Activate Virtual Environment
echo   venv\Scripts\activate.bat
echo.
echo Step 3: Install Dependencies
echo   pip install -r requirements.txt
echo.
echo Step 4: Initialize Database
echo   python -c "from app import init_db; init_db()"
echo.
echo Step 5: Train Plant Model (IMPORTANT!)
echo   python train_model.py
echo   [This takes 30-120 minutes depending on your PC]
echo.
echo Step 6: Run Application (in another terminal)
echo   python app.py
echo.
echo Step 7: Open Browser
echo   http://localhost:5000
echo.
echo === CLEANUP (Optional) ===
echo python cleanup.py
echo.
echo ===================================================
echo  Key Files
echo ===================================================
echo app.py              - Main Flask application
echo train_model.py      - Plant identification model trainer
echo requirements.txt    - Python package dependencies
echo templates/          - HTML pages
echo static/            - CSS and JavaScript
echo train/             - Plant training dataset (65 classes)
echo models/            - Trained models (created by train_model.py)
echo.
echo ===================================================
echo  Troubleshooting
echo ===================================================
echo.
echo "ModuleNotFoundError" error:
echo   - Run: pip install -r requirements.txt
echo.
echo Port 5000 already in use:
echo   - Change port in app.py line 280
echo   - Or stop other app using port 5000
echo.
echo Database locked:
echo   - Delete ayushvi.db file
echo   - Restart application
echo.
echo Plant identification not working:
echo   - Train the model: python train_model.py
echo   - Check models/ folder has files
echo.
echo ===================================================
echo  Questions?
echo ===================================================
echo Read: README.md or SETUP_GUIDE.md
echo.
pause
