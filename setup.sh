#!/bin/bash

set -e

echo "🚀 Setting up DDoS Detection ML Component..."

# Check Python version
PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}' | cut -d. -f1,2)
PYTHON_MAJOR=$(echo $PYTHON_VERSION | cut -d. -f1)
PYTHON_MINOR=$(echo $PYTHON_VERSION | cut -d. -f2)

if [ "$PYTHON_MAJOR" -lt 3 ] || ([ "$PYTHON_MAJOR" -eq 3 ] && [ "$PYTHON_MINOR" -lt 9 ]); then
    echo "❌ Python 3.9+ is required. Found: Python $PYTHON_VERSION"
    exit 1
fi

echo "✅ Python version: $(python3 --version)"

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv
source venv/bin/activate

# Upgrade pip
echo "⬆️  Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Create necessary directories
echo "📁 Creating directories..."
mkdir -p models
mkdir -p data
mkdir -p logs
mkdir -p tests

# Train initial model
echo "🤖 Training initial ML model..."
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
python src/ml/train_model.py

# Run tests
echo "✅ Running tests..."
pytest tests/ -v

echo "✅ Setup complete!"
echo ""
echo "To activate the virtual environment: source venv/bin/activate"
echo "To run the API: uvicorn src.api.main:app --reload"
echo "To run with Docker: docker-compose up -d"
