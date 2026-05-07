#!/bin/bash

# Pokedex Flask Application Starter Script

echo "🔴 Pokedex Flask Application"
echo "============================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.7 or higher."
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🚀 Activating virtual environment..."
source venv/bin/activate

# Install/upgrade dependencies
echo "📚 Installing dependencies..."
pip install -r requirements.txt

# Run the Flask app
echo ""
echo "✅ Starting Flask server..."
echo "🌐 Visit http://localhost:5000 in your browser"
echo ""
python app.py
