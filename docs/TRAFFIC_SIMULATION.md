# Traffic Simulation Guide

## Overview

The traffic simulator generates realistic network traffic patterns and sends them to the DDoS detection API, allowing you to test and demonstrate the ML model's detection capabilities.

## Quick Start

### Option 1: Automated Demo

```bash
# Starts API and runs 60-second demo automatically
./scripts/start_demo.sh
```

### Option 2: Manual Setup

**Terminal 1 - Start API:**
```bash
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
uvicorn src.api.main:app --reload
```

**Terminal 2 - Run Simulator:**
```bash
python scripts/simulate_traffic.py --mode demo --duration 60
```

## Simulation Modes

### Demo Mode (Default)

Runs for a specified duration and shows statistics at the end:

```bash
python scripts/simulate_traffic.py --mode demo --duration 60 --interval 2
```

**Parameters:**
- `--duration`: How long to run (seconds)
- `--interval`: Time between requests (seconds)

### Continuous Mode

Runs indefinitely until stopped (Ctrl+C):

```bash
python scripts/simulate_traffic.py --mode continuous --interval 2
```

## Traffic Patterns

The simulator generates 5 types of traffic:

1. **Normal Traffic** (60%)
   - Moderate packet rates
   - Diverse IPs and ports
   - Balanced protocols

2. **SYN Flood** (15%)
   - High packet rate (20K-100K pps)
   - Many source IPs, single target
   - Overwhelming SYN flags

3. **UDP Flood** (10%)
   - Very high UDP packet rate
   - Random source IPs/ports
   - Targets DNS/UDP services

4. **ICMP Flood** (10%)
   - Extremely high ICMP rate
   - Small packet sizes
   - Ping flood pattern

5. **HTTP Flood** (5%)
   - High request rate
   - Legitimate-looking traffic
   - Distributed sources

## Example Output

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

================================================================================
📊 Simulation Statistics
================================================================================
Total Requests:     30
Normal Traffic:     18 (60.0%)
DDoS Detected:      12 (40.0%)
Errors:             0
================================================================================
```

## Advanced Usage

### Custom API URL

```bash
python scripts/simulate_traffic.py --url http://localhost:8080
```

### Faster Simulation

```bash
python scripts/simulate_traffic.py --interval 0.5 --duration 30
```

### Load Testing

```bash
# Run multiple simulators in parallel
for i in {1..5}; do
    python scripts/simulate_traffic.py --url http://localhost:8000 --mode continuous &
done
```

## Integration with Load Testing

The simulator can be used alongside Locust for comprehensive testing:

```bash
# Terminal 1: API
uvicorn src.api.main:app --reload

# Terminal 2: Traffic Simulator (realistic patterns)
python scripts/simulate_traffic.py --mode continuous

# Terminal 3: Locust (load testing)
locust -f tests/load_test.py --headless --users 50 --spawn-rate 5
```

## API Endpoints Used

- `GET /health` - Health check
- `POST /detect` - DDoS detection endpoint

## Troubleshooting

### API Not Available

```
❌ API is not available at http://localhost:8000
   Please start the API first: uvicorn src.api.main:app --reload
```

**Solution:** Start the API server first.

### Connection Errors

```
❌ Request failed: Connection refused
```

**Solution:** Check that the API is running and the URL is correct.

### Timeout Errors

```
❌ Request failed: Read timeout
```

**Solution:** The API might be overloaded. Increase the interval or reduce load.

## Custom Traffic Patterns

You can modify `scripts/simulate_traffic.py` to add custom traffic patterns:

```python
def generate_custom_attack(self) -> Dict[str, Any]:
    """Your custom attack pattern"""
    return {
        "packet_count": ...,
        "byte_count": ...,
        # ... other fields
    }
```

Then add it to the `attack_types` list in `run_demo()` or `run_continuous()`.
