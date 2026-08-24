#!/usr/bin/env python3
"""
Ayushvi - Plant Health & Mood Tracking Application
Setup and Installation Script
"""

import os
import sys
import subprocess
from pathlib import Path

def print_header():
    """Print welcome header"""
    print("\n" + "="*50)
    print("  🌿 AYUSHVI - Setup Script")
    print("  Plant Health & Mood Tracking")
    print("="*50 + "\n")

def check_python():
    """Check if Python version is compatible"""
    print("✓ Checking Python version...", end=" ")
    if sys.version_info < (3, 7):
        print("❌ FAILED")
        print("Error: Python 3.7 or higher is required")
        print(f"You have Python {sys.version_info.major}.{sys.version_info.minor}")
        sys.exit(1)
    print(f"✓ OK (Python {sys.version_info.major}.{sys.version_info.minor})")

def check_requirements():
    """Check if required files exist"""
    print("✓ Checking required files...", end=" ")
    required_files = ['app.py', 'requirements.txt', 'templates/', 'static/']
    
    for file in required_files:
        if not Path(file).exists():
            print("❌ FAILED")
            print(f"Error: Missing {file}")
            sys.exit(1)
    print("✓ OK")

def create_venv():
    """Create virtual environment"""
    print("✓ Setting up virtual environment...", end=" ")
    if not Path('venv').exists():
        subprocess.check_call([sys.executable, '-m', 'venv', 'venv'])
    print("✓ OK")

def install_dependencies():
    """Install required packages"""
    print("✓ Installing dependencies...", end=" ")
    
    if sys.platform == 'win32':
        python_exe = 'venv\\Scripts\\python.exe'
        pip_exe = 'venv\\Scripts\\pip.exe'
    else:
        python_exe = 'venv/bin/python'
        pip_exe = 'venv/bin/pip'
    
    subprocess.check_call([pip_exe, 'install', '-q', '-r', 'requirements.txt'])
    print("✓ OK")

def init_database():
    """Initialize the database"""
    print("✓ Initializing database...", end=" ")
    
    if sys.platform == 'win32':
        python_exe = 'venv\\Scripts\\python.exe'
    else:
        python_exe = 'venv/bin/python'
    
    code = "from app import init_db; init_db()"
    subprocess.check_call([python_exe, '-c', code])
    print("✓ OK")

def print_next_steps():
    """Print next steps"""
    print("\n" + "="*50)
    print("  ✓ Setup Complete!")
    print("="*50 + "\n")
    
    print("📝 To start the application:\n")
    
    if sys.platform == 'win32':
        print("   1. Run: python app.py")
        print("   2. Or double-click: run.bat\n")
    else:
        print("   1. Activate environment: source venv/bin/activate")
        print("   2. Run: python app.py\n")
    
    print("🌐 Then open your browser to: http://localhost:5000\n")
    print("📚 For more info, see: README.md\n")
    print("="*50 + "\n")

def main():
    """Main setup function"""
    try:
        print_header()
        check_python()
        check_requirements()
        create_venv()
        install_dependencies()
        init_database()
        print_next_steps()
    except Exception as e:
        print("❌ FAILED")
        print(f"\nError: {e}")
        print("\nSetup failed. Please check the error above.")
        sys.exit(1)

if __name__ == '__main__':
    main()
