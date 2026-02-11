#!/bin/bash

# Start demo: API + Traffic Simulator

set -e

API_URL=${1:-http://localhost:8000}
PORT=${PORT:-8000}

echo "🚀 Starting DDoS Detection Demo"
echo "================================"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found. Run ./setup.sh first"
    exit 1
fi

# Activate virtual environment
source venv/bin/activate
export PYTHONPATH="${PYTHONPATH}:$(pwd)"

# Check if API is already running
if curl -s "$API_URL/health" > /dev/null 2>&1; then
    echo "✅ API is already running at $API_URL"
else
    echo "📡 Starting API server..."
    # Start API in background
    uvicorn src.api.main:app --host 0.0.0.0 --port $PORT > /tmp/ddos_api.log 2>&1 &
    API_PID=$!
    echo "   API PID: $API_PID"
    echo "   Logs: /tmp/ddos_api.log"
    
    # Wait for API to be ready
    echo "   Waiting for API to start..."
    for i in {1..30}; do
        if curl -s "$API_URL/health" > /dev/null 2>&1; then
            echo "   ✅ API is ready!"
            break
        fi
        sleep 1
    done
    
    if ! curl -s "$API_URL/health" > /dev/null 2>&1; then
        echo "   ❌ API failed to start. Check logs: /tmp/ddos_api.log"
        kill $API_PID 2>/dev/null || true
        exit 1
    fi
fi

echo ""
echo "🎭 Starting traffic simulation..."
echo ""

# Run traffic simulator
python scripts/simulate_traffic.py --url "$API_URL" --mode demo --duration 60 --interval 2

echo ""
echo "✅ Demo complete!"
echo ""
echo "To stop the API: pkill -f 'uvicorn src.api.main:app'"
echo "Or check logs: tail -f /tmp/ddos_api.log"
