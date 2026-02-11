# Quick Demo Guide

## 🚀 Fastest Way to See It in Action

### One-Command Demo

```bash
./scripts/start_demo.sh
```

This will:
1. ✅ Check/start the API server
2. 🎭 Run traffic simulation for 60 seconds
3. 📊 Show detection results in real-time
4. 📈 Display statistics at the end

## What You'll See

```
🚀 DDoS Detection Traffic Simulator
================================================================================
API URL: http://localhost:8000
Duration: 60 seconds
Interval: 2.0 seconds
================================================================================
✅ API is healthy, starting simulation...

[14:23:15] ✅ Normal            | Label: Normal         | Confidence: 98.45% | Packets/sec: 67
[14:23:17] ✅ Normal            | Label: Normal         | Confidence: 97.23% | Packets/sec: 89
[14:23:19] 🚨 DDoS DETECTED     | Label: SYN Flood      | Confidence: 99.87% | Packets/sec: 45234
[14:23:21] ✅ Normal            | Label: Normal         | Confidence: 96.12% | Packets/sec: 45
[14:23:23] 🚨 DDoS DETECTED     | Label: UDP Flood      | Confidence: 99.92% | Packets/sec: 67890
...
```

## Manual Setup (Two Terminals)

### Terminal 1: Start API
```bash
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
uvicorn src.api.main:app --reload
```

### Terminal 2: Simulate Traffic
```bash
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
python scripts/simulate_traffic.py --mode demo --duration 60
```

## Simulation Options

### Demo Mode (60 seconds)
```bash
python scripts/simulate_traffic.py --mode demo --duration 60
```

### Continuous Mode (runs until Ctrl+C)
```bash
python scripts/simulate_traffic.py --mode continuous
```

### Custom Duration
```bash
python scripts/simulate_traffic.py --mode demo --duration 120 --interval 1
```

### Different API URL
```bash
python scripts/simulate_traffic.py --url http://localhost:8080
```

## Traffic Patterns Generated

- **60% Normal Traffic** - Regular browsing patterns
- **15% SYN Flood** - High-rate TCP SYN attacks
- **10% UDP Flood** - UDP-based attacks
- **10% ICMP Flood** - Ping flood attacks
- **5% HTTP Flood** - Layer 7 attacks

## Using Make Commands

```bash
make demo      # Run full demo
make simulate  # Run simulator only (API must be running)
```

## Test the API Manually

```bash
# Health check
curl http://localhost:8000/health

# Test detection
curl -X POST http://localhost:8000/detect \
  -H "Content-Type: application/json" \
  -d '{
    "packet_count": 50000,
    "byte_count": 5000000,
    "duration": 1.0,
    "unique_src_ips": 1000,
    "unique_dst_ips": 1,
    "unique_src_ports": 1000,
    "unique_dst_ports": 1,
    "tcp_count": 45000,
    "udp_count": 4000,
    "icmp_count": 1000,
    "syn_count": 40000,
    "fin_count": 1000,
    "rst_count": 4000
  }'
```

## Troubleshooting

**API not starting?**
```bash
# Check if port is in use
lsof -i :8000

# Kill existing process
pkill -f "uvicorn src.api.main:app"
```

**Model not found?**
```bash
# Train the model first
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
python src/ml/train_model.py
```

**Import errors?**
```bash
# Always set PYTHONPATH
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
```

## Next Steps

- See [docs/TRAFFIC_SIMULATION.md](docs/TRAFFIC_SIMULATION.md) for detailed documentation
- Check [docs/ML_MODEL.md](docs/ML_MODEL.md) for ML model details
- Review [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md) for production deployment
