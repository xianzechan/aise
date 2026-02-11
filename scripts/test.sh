#!/bin/bash

set -e

echo "🧪 Running test suite..."

# Activate virtual environment if it exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Run unit tests
echo "📋 Running unit tests..."
pytest tests/ -v --cov=src --cov-report=term-missing

# Run code quality checks
echo "🔍 Running code quality checks..."
black --check src/ tests/ || echo "⚠️  Black formatting issues found"
flake8 src/ tests/ || echo "⚠️  Flake8 linting issues found"

echo "✅ Tests complete!"
