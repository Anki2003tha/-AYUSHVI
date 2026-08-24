#!/bin/bash

# Ayushvi - Flask Application Launcher for Mac/Linux

echo ""
echo "===================================="
echo "  Ayushvi Plant Health & Mood Tracker"
echo "===================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    echo "Please install Python from https://www.python.org/"
    exit 1
fi

# Check if venv exists, if not create it
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -q -r requirements.txt

# Initialize database
echo "Initializing database..."
python -c "from app import init_db; init_db()"

# Start the application
echo ""
echo "===================================="
echo "  Starting Ayushvi Application"
echo "===================================="
echo ""
echo "Opening application at: http://localhost:5000"
echo "Press Ctrl+C to stop the server"
echo ""

python app.py
