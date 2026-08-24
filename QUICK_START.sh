#!/bin/bash
# Ayushvi - Linux/Mac Quick Start Guide

echo ""
echo "╔════════════════════════════════════════════════╗"
echo "║          🌿 AYUSHVI - Quick Start 🌿           ║"
echo "║  Plant Health & Mood Tracking Application      ║"
echo "╚════════════════════════════════════════════════╝"
echo ""

echo "📋 Prerequisites Check:"
echo "================================"

# Check Python
if command -v python3 &> /dev/null; then
    VERSION=$(python3 --version)
    echo "✓ Python: $VERSION"
else
    echo "✗ Python 3 not found!"
    echo "  Install from: https://www.python.org/"
    exit 1
fi

# Check pip
if command -v pip3 &> /dev/null; then
    echo "✓ pip: Ready"
else
    echo "✗ pip not found!"
    exit 1
fi

echo ""
echo "🚀 SETUP STEPS:"
echo "================================"

# Create venv if needed
if [ ! -d "venv" ]; then
    echo "1️⃣  Creating virtual environment..."
    python3 -m venv venv
    echo "   ✓ Created"
else
    echo "1️⃣  Virtual environment exists ✓"
fi

# Activate venv
echo "2️⃣  Activating virtual environment..."
source venv/bin/activate
echo "   ✓ Activated"

# Install dependencies
echo "3️⃣  Installing dependencies..."
pip install -q -r requirements.txt
echo "   ✓ Installed"

# Initialize database
echo "4️⃣  Initializing database..."
python -c "from app import init_db; init_db()"
echo "   ✓ Database ready"

echo ""
echo "🤖 IMPORTANT: Train the Plant Model"
echo "================================"
echo ""
echo "Option A: Automatic Training (Recommended)"
echo "  python train_model.py"
echo "  [Runs in this terminal, takes 30-120 minutes]"
echo ""
echo "Option B: Background Training"
echo "  nohup python train_model.py > training.log 2>&1 &"
echo "  tail -f training.log  [to monitor]"
echo ""

# Offer to train now
read -p "Start training now? (y/n) " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "Starting training..."
    python train_model.py
fi

echo ""
echo "🌐 RUNNING THE APPLICATION"
echo "================================"
echo ""
echo "Option 1: Simple (Recommended for first time)"
echo "  python app.py"
echo ""
echo "Option 2: Background (Keep terminal free)"
echo "  nohup python app.py > app.log 2>&1 &"
echo ""
echo "Then open: http://localhost:5000"
echo ""

# Offer to run app now
read -p "Start the application now? (y/n) " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "Starting application..."
    echo "Open http://localhost:5000 in your browser"
    python app.py
fi

echo ""
echo "╔════════════════════════════════════════════════╗"
echo "║              ✅ SETUP COMPLETE                ║"
echo "╚════════════════════════════════════════════════╝"
echo ""
echo "📚 Documentation:"
echo "   - README.md - Main documentation"
echo "   - SETUP_GUIDE.md - Detailed guide"
echo "   - PROJECT_SUMMARY.md - Complete overview"
echo ""
echo "🌐 Access: http://localhost:5000"
echo ""
echo "Happy plant tracking! 🌿💚"
echo ""
