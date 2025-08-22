#!/bin/bash

# Uniresa Automation Suite Startup Script

echo "🚀 Starting Uniresa Automation Suite..."
echo "========================================"

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "❌ Virtual environment not found. Please run setup first."
    exit 1
fi

# Activate virtual environment and run the application
echo "🔧 Activating virtual environment..."
source .venv/bin/activate

echo "📦 Checking dependencies..."
pip install -r requirements.txt --quiet

echo "🧪 Running setup test..."
python test_setup.py

echo ""
echo "🌐 Starting Flask application..."
echo "📍 Access the application at: http://localhost:5000"
echo "📧 Email Automation: http://localhost:5000/email-automation"
echo ""
echo "⚠️  Note: Update .env file with your email credentials before sending emails"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

python app.py
